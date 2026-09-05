from typing import Any, Dict

from neuro_san.interfaces.coded_tool import CodedTool


class ServiceNowIncidentTool(CodedTool):
   def invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]):
       incident_id = args.get("incident_id")
       if incident_id == "INC0012345":
           return {
               "incident_id": "INC0012345",
               "number": "INC0012345",
               "service": "Payment API",
               "environment": "Production",
               "short_description": "Payment API returning HTTP 500 errors",
               "description": (
                   "Customers are experiencing payment failures. "
                   "HTTP 500 errors increased significantly."
               ),
               "impact": "1 - High",
               "urgency": "1 - High",
               "priority": "P1",
               "state": "In Progress",
               "business_impact": (
                   "Customers are unable to complete payments."
               ),
               "assignment_group": "Production Support",
               "caller": "Payments Operations",
           }
       return {
           "incident_id": incident_id,
           "status": "not_found",
           "message": "No mock ServiceNow incident available."
       }
       
class ServiceNowUpdateTool(CodedTool):
   def invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]):
       incident_id = args.get("incident_id")
       update = args.get("update")
       if incident_id == "INC0012345":
           return {
               "incident_id": incident_id,
               "status": "updated",
               "message": "ServiceNow incident updated successfully.",
               "work_notes": update,
               "updated_by": "AI Incident Response Agent",
           }
       return {
           "incident_id": incident_id,
           "status": "not_found",
           "message": "No mock ServiceNow incident available."
       }