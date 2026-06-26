from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import io
from models.deal import Deal
from models.pipeline import Pipeline
from models.pipeline_db import PipelineDB
from models.report_generator import ReportGenerator

app = Flask(__name__)
app.secret_key = "sales_secret_123"
db = PipelineDB()

@app.route("/", methods=["GET", "POST"])
def index():
    rep_filter = request.args.get("rep", "all")
    all_reps = db.get_all_reps()

    if rep_filter == "all":
        deals_data = db.get_all_deals()
    else:
        deals_data = db.get_deals_by_rep(rep_filter)

    deals = [Deal(d["id"], d["name"], d["stage"], d["value"],
                  d["rep_name"], d["date_created"], d["date_closed"])
             for d in deals_data]

    pipeline = Pipeline(deals)
    charts = {}

    if deals:
        deals_dicts = [d.to_dict() for d in deals]
        rg = ReportGenerator(deals_dicts)
        charts["funnel"]       = rg.stage_funnel_chart(pipeline.deals_by_stage())
        charts["revenue_rep"]  = rg.revenue_by_rep_chart(pipeline.revenue_by_rep())
        charts["distribution"] = rg.deal_value_distribution()
        charts["win_rate"]     = rg.win_rate_by_rep_chart(deals_dicts)

    metrics = {
        "total_deals": pipeline.total_deals(),
        "total_revenue": pipeline.total_revenue(),
        "win_rate": pipeline.win_rate(),
        "avg_deal_value": pipeline.avg_deal_value(),
        "avg_deal_duration": pipeline.avg_deal_duration()
    }

    return render_template("index.html", metrics=metrics, charts=charts,
                           deals=deals_data, all_reps=all_reps, rep_filter=rep_filter)


@app.route("/add", methods=["GET", "POST"])
def add_deal():
    if request.method == "POST":
        try:
            deal = Deal(
                deal_id=None,
                name=request.form.get("name"),
                stage=request.form.get("stage"),
                value=float(request.form.get("value")),
                rep_name=request.form.get("rep_name"),
                date_created=request.form.get("date_created"),
                date_closed=request.form.get("date_closed") or None
            )
            db.add_deal(deal)
            flash("Deal added successfully!", "success")
            return redirect(url_for("index"))
        except Exception as e:
            flash(f"Error: {str(e)}", "error")
    return render_template("add_deal.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("csv_file")
        if not file or file.filename == "":
            flash("Please upload a CSV file.", "error")
            return redirect(url_for("upload"))
        try:
            stream = io.StringIO(file.stream.read().decode("utf-8"))
            df = pd.read_csv(stream)
            df.columns = df.columns.str.strip().str.lower()

            required = {"deal_name", "stage", "value", "rep_name", "date_created"}
            if not required.issubset(set(df.columns)):
                flash("CSV must have: deal_name, stage, value, rep_name, date_created", "error")
                return redirect(url_for("upload"))

            for _, row in df.iterrows():
                deal = Deal(
                    deal_id=None,
                    name=str(row["deal_name"]),
                    stage=str(row["stage"]),
                    value=float(row["value"]),
                    rep_name=str(row["rep_name"]),
                    date_created=str(row["date_created"]),
                    date_closed=str(row["date_closed"]) if "date_closed" in df.columns and pd.notna(row.get("date_closed")) else None
                )
                db.add_deal(deal)
            flash(f"Uploaded {len(df)} deals successfully!", "success")
            return redirect(url_for("index"))
        except Exception as e:
            flash(f"Error: {str(e)}", "error")
    return render_template("upload.html")


@app.route("/delete/<int:deal_id>", methods=["POST"])
def delete_deal(deal_id):
    db.delete_deal(deal_id)
    flash("Deal deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)