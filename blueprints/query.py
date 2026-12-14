"""成绩查询页：按学号或姓名关键词过滤。

关键词为空时列出全部记录；查不到时由模板给出提示。
"""

from flask import Blueprint, render_template, request

from core.storage import load_records

bp = Blueprint("query", __name__)


@bp.get("/query")
def query():
    keyword = (request.args.get("keyword") or "").strip()
    records = load_records()
    if keyword:
        records = [
            r for r in records
            if keyword in str(r.get("student_id", ""))
            or keyword in str(r.get("name", ""))
        ]
    return render_template("query/index.html", records=records, keyword=keyword)
