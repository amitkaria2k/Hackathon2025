"""
AI Documentation Assistant - Main Application
Automates the full lifecycle of project documentation with AI.
"""

from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.agents.document_generator import DocumentGeneratorAgent
from src.agents.dynamic_updater import DynamicUpdaterAgent
from src.agents.workflow_manager import WorkflowManagerAgent
from src.services.ai_service import ai_service
from src.services.integration_services import (
    jira_service,
    network_service,
    sharepoint_service,
)

app = FastAPI(
    title="AI Documentation Assistant",
    description="Automates project documentation lifecycle with AI",
    version="1.0.0",
)

# Initialize agents
doc_generator = DocumentGeneratorAgent()
workflow_manager = WorkflowManagerAgent()
dynamic_updater = DynamicUpdaterAgent()


# Request/Response Models
class ProjectParameters(BaseModel):
    project_name: str
    product_type: str
    process_library: str
    requirements: List[str]
    operating_conditions: Dict[str, str]
    team_members: List[str]
    timeline: str


class DocumentUpdateRequest(BaseModel):
    document_id: str
    changes: Dict[str, str]
    reason: str


class WorkflowStatusResponse(BaseModel):
    document_id: str
    status: str
    approvers: List[str]
    current_stage: str
    last_updated: datetime


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "AI Documentation Assistant is running",
        "version": "1.0.0",
        "status": "healthy",
    }


@app.post("/generate_documents")
async def generate_documents(params: ProjectParameters):
    """
    Generate complete project documentation based on parameters
    """
    try:
        # Generate documents using AI agent
        documents = await doc_generator.generate_project_documents(params)

        # Create workflow for generated documents
        workflow_id = await workflow_manager.create_approval_workflow(documents)

        return {
            "success": True,
            "documents": documents,
            "workflow_id": workflow_id,
            "message": "Documents generated successfully",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/update_document")
async def update_document(update_request: DocumentUpdateRequest):
    """
    Update a document and propagate changes to dependent documents
    """
    try:
        # Update the document
        updated_doc = await dynamic_updater.update_document(
            update_request.document_id, update_request.changes, update_request.reason
        )

        # Find and update dependent documents
        affected_docs = await dynamic_updater.propagate_changes(
            update_request.document_id
        )

        # Trigger re-approval workflow
        workflow_id = await workflow_manager.trigger_reapproval(
            update_request.document_id, affected_docs
        )

        return {
            "success": True,
            "updated_document": updated_doc,
            "affected_documents": affected_docs,
            "new_workflow_id": workflow_id,
            "message": "Document updated and changes propagated",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/workflow_status/{document_id}")
async def get_workflow_status(document_id: str):
    """
    Get current approval status for a document
    """
    try:
        status = await workflow_manager.get_workflow_status(document_id)
        return status
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Workflow not found: {str(e)}")


@app.get("/export_document/{document_id}")
async def export_document(document_id: str, format: str = "pdf"):
    """
    Export document in specified format (pdf, docx, markdown)
    """
    try:
        file_path = await doc_generator.export_document(document_id, format)
        return FileResponse(
            path=file_path,
            filename=f"document_{document_id}.{format}",
            media_type="application/octet-stream",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/process_libraries")
async def get_process_libraries():
    """
    Get available process libraries for document generation
    """
    return {
        "libraries": [
            "ISO 9001",
            "PMBOK",
            "PRINCE2",
            "Agile",
            "Waterfall",
            "ITIL",
            "COBIT",
            "Six Sigma",
            "Lean",
            "Custom",
        ]
    }


@app.get("/document_types")
async def get_document_types():
    """
    Get available document types that can be generated
    """
    return {
        "document_types": [
            "Project Management Plan (PMP)",
            "Project Charter",
            "Time Management Plan",
            "Configuration Management Plan",
            "Communication Plan",
            "Risk Management Plan",
            "Quality Management Plan",
            "Technical Specifications",
            "Requirements Document",
            "Test Plan",
            "Deployment Plan",
        ]
    }


# Integration Endpoints


@app.post("/upload_to_sharepoint")
async def upload_to_sharepoint(document_id: str, folder_path: str = "Documents"):
    """Upload a document to SharePoint"""
    try:
        # Get document from generator
        if document_id in doc_generator.generated_documents:
            document = doc_generator.generated_documents[document_id]
            result = sharepoint_service.upload_document(
                document["content"], f"{document['id']}.html", folder_path
            )
            return result
        else:
            raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/create_jira_task")
async def create_jira_approval_task(document_id: str, approver: str):
    """Create a Jira task for document approval"""
    try:
        if document_id in doc_generator.generated_documents:
            document = doc_generator.generated_documents[document_id]
            result = jira_service.create_approval_task(document, approver)
            return result
        else:
            raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/jira_tasks/{username}")
async def get_user_jira_tasks(username: str):
    """Get pending Jira tasks for a user"""
    try:
        tasks = jira_service.get_user_tasks(username)
        return {"tasks": tasks}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/save_to_network")
async def save_to_network_folder(document_id: str, subfolder: str = ""):
    """Save document to network folder"""
    try:
        if document_id in doc_generator.generated_documents:
            document = doc_generator.generated_documents[document_id]
            result = network_service.save_document_to_network(
                document["content"], f"{document['id']}.html", subfolder
            )
            return result
        else:
            raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/network_templates")
async def get_network_templates():
    """Get available templates from network folder"""
    try:
        templates = network_service.list_available_templates()
        return {"templates": templates}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai_enhance")
async def ai_enhance_document(document_id: str):
    """Enhance document content using AI"""
    try:
        if document_id in doc_generator.generated_documents:
            document = doc_generator.generated_documents[document_id]
            # Mock project params for enhancement
            project_params = {
                "product_type": "Software Application",
                "process_library": "PMBOK",
                "timeline": "6 months",
            }
            enhanced_content = await ai_service.enhance_document_content(
                document["content"], document["type"], project_params
            )

            # Update document with enhanced content
            document["content"] = enhanced_content
            document["ai_enhanced"] = True
            document["last_modified"] = datetime.now()

            return {"success": True, "document_id": document_id, "enhanced": True}
        else:
            raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/ai_recommendations/{document_type}")
async def get_ai_recommendations(document_type: str):
    """Get AI recommendations for a document type"""
    try:
        project_params = {
            "product_type": "Software Application",
            "process_library": "PMBOK",
            "timeline": "6 months",
            "team_members": ["PM", "Tech Lead", "Developer"],
            "requirements": ["Feature A", "Feature B"],
        }
        recommendations = await ai_service.generate_recommendations(
            document_type, project_params
        )
        return {"recommendations": recommendations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
