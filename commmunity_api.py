

from flask import Blueprint, request, jsonify
from services.community_report_service import CommunityReportService

community_api = Blueprint("community_api", __name__)

service = CommunityReportService()


@community_api.route("/api/community-report", methods=["POST"])
def submit_community_report():

    data = request.get_json(silent=True) or {}

    location = data.get("location", "").strip()
    report_type = data.get("report_type", "").strip()
    description = data.get("description", "").strip()
    name = data.get("name", "").strip()

    if not location or not report_type or not description:
        return jsonify({
            "success": False,
            "message": "Please complete all required fields."
        }), 400

    result = service.submit_report(
        name, location, report_type, description
    )

    return jsonify(result), 200 if result["success"] else 400
