"""
AI Documentation Assistant - Simplified Demo
This demo shows the core functionality without external dependencies
"""

import os
from datetime import datetime
from typing import Any, Dict, List


class SimpleDocumentGenerator:
    """Simplified document generator for demo purposes"""

    def __init__(self):
        self.generated_documents = {}

    def generate_project_documents(self, params) -> Dict[str, Any]:
        """Generate project documents using simple templates"""
        documents = {}

        # Generate Project Management Plan
        documents["pmp"] = self._generate_pmp(params)

        # Generate Project Charter
        documents["charter"] = self._generate_charter(params)

        # Generate Risk Management Plan
        documents["risk_plan"] = self._generate_risk_plan(params)

        # Store generated documents
        self.generated_documents.update(documents)

        return documents

    def _generate_pmp(self, params) -> Dict[str, Any]:
        """Generate Project Management Plan"""
        content = f"""
# Project Management Plan - {params["project_name"]}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Product Type:** {params["product_type"]}
**Process Library:** {params["process_library"]}
**Timeline:** {params["timeline"]}

## Project Overview
This Project Management Plan provides a comprehensive framework for managing the {params["project_name"]} project according to {params["process_library"]} standards.

## Requirements
"""
        for req in params["requirements"]:
            content += f"- {req}\n"

        content += f"""
## Team Structure
**Team Members:** {", ".join(params["team_members"])}

## Operating Conditions
"""
        for condition, value in params["operating_conditions"].items():
            content += f"- **{condition}:** {value}\n"

        content += """
## Project Management Approach
This project will be managed using systematic methodology, ensuring compliance with industry standards and best practices.

### Key Success Factors
- All requirements met within specified timeline
- Budget adherence within 5% variance  
- Quality standards achieved
- Stakeholder satisfaction maintained
"""

        return {
            "id": f"pmp_{params['project_name'].lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "title": f"Project Management Plan - {params['project_name']}",
            "content": content,
            "type": "project_management_plan",
            "created_date": datetime.now(),
            "status": "draft",
            "dependencies": [],
        }

    def _generate_charter(self, params) -> Dict[str, Any]:
        """Generate Project Charter"""
        content = f"""
# Project Charter - {params["project_name"]}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Project Purpose and Justification
The {params["project_name"]} project aims to deliver a {params["product_type"]} solution that meets critical business needs and strategic objectives.

## Project Objectives
"""
        for req in params["requirements"]:
            content += f"- {req}\n"

        content += f"""
## Project Scope
**In Scope:**
- {params["product_type"]} development and implementation
- System integration and testing
- User training and documentation
- Go-live support and initial maintenance

**Out of Scope:**
- Legacy system decommissioning
- Long-term maintenance (beyond 30 days post go-live)
- Additional feature requests not in initial requirements

## Team and Stakeholders
**Core Team:** {", ".join(params["team_members"])}

## High-Level Timeline
**Project Duration:** {params["timeline"]}

## Success Criteria
- All functional requirements implemented and tested
- Performance benchmarks achieved
- User acceptance criteria met
- Project delivered on time and within budget
"""

        return {
            "id": f"charter_{params['project_name'].lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "title": f"Project Charter - {params['project_name']}",
            "content": content,
            "type": "project_charter",
            "created_date": datetime.now(),
            "status": "draft",
            "dependencies": [],
        }

    def _generate_risk_plan(self, params) -> Dict[str, Any]:
        """Generate Risk Management Plan"""
        content = f"""
# Risk Management Plan - {params["project_name"]}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Product Type:** {params["product_type"]}

## Risk Management Overview
This Risk Management Plan describes how risks will be identified, analyzed, monitored, and controlled throughout the {params["project_name"]} project lifecycle.

## Key Project Risks

### High Priority Risks
1. **Resource Availability**
   - Probability: Medium | Impact: High
   - Mitigation: Maintain resource buffer and backup team members

2. **Scope Creep**
   - Probability: High | Impact: High  
   - Mitigation: Strict change control process and stakeholder management

3. **Technology Complexity**
   - Probability: Medium | Impact: Medium
   - Mitigation: Proof of concept development and expert consultation

### Medium Priority Risks
1. **Timeline Delays**
   - Probability: Medium | Impact: Medium
   - Mitigation: Agile methodology with regular milestone reviews

2. **Budget Overrun**
   - Probability: Low | Impact: High
   - Mitigation: Regular budget monitoring and variance analysis

## Risk Monitoring
- Weekly risk reviews during team meetings
- Monthly risk register updates
- Quarterly comprehensive risk assessments

## Success Criteria
- No critical risks materialize without appropriate response
- Risk response effectiveness > 85%
- Risk-related project delays < 10% of total timeline
"""

        return {
            "id": f"riskplan_{params['project_name'].lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "title": f"Risk Management Plan - {params['project_name']}",
            "content": content,
            "type": "risk_management_plan",
            "created_date": datetime.now(),
            "status": "draft",
            "dependencies": ["pmp"],
        }


class SimpleWorkflowManager:
    """Simplified workflow manager for demo purposes"""

    def __init__(self):
        self.workflows = {}

    def create_approval_workflow(self, documents: Dict[str, Any]) -> str:
        """Create approval workflow for generated documents"""
        workflow_id = f"workflow_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        for doc_key, document in documents.items():
            workflow = {
                "document_id": document["id"],
                "document_type": document["type"],
                "status": "pending_approval",
                "current_stage": "initial_review",
                "approvers": ["project_manager", "tech_lead"],
                "created_date": datetime.now(),
                "last_updated": datetime.now(),
            }

            self.workflows[f"{workflow_id}_{document['id']}"] = workflow

        return workflow_id

    def get_workflow_status(self, document_id: str) -> Dict[str, Any]:
        """Get workflow status for a document"""
        for workflow_key, workflow in self.workflows.items():
            if workflow["document_id"] == document_id:
                return {
                    "document_id": workflow["document_id"],
                    "status": workflow["status"],
                    "current_stage": workflow["current_stage"],
                    "approvers": workflow["approvers"],
                    "last_updated": workflow["last_updated"],
                }

        return {"error": f"No workflow found for document {document_id}"}


class SimpleDynamicUpdater:
    """Simplified dynamic updater for demo purposes"""

    def __init__(self):
        self.documents = {}
        self.change_history = {}

    def register_documents(self, documents: Dict[str, Any]):
        """Register documents with the updater"""
        # Store documents by their ID for easy lookup
        for doc_key, document in documents.items():
            self.documents[document["id"]] = document

    def update_document(
        self, document_id: str, changes: Dict[str, str], reason: str
    ) -> Dict[str, Any]:
        """Update a document with specified changes"""
        if document_id not in self.documents:
            raise ValueError(f"Document {document_id} not found")

        document = self.documents[document_id].copy()

        # Apply changes
        for field, new_value in changes.items():
            if field in document:
                old_value = document[field]
                document[field] = new_value

                # Record change in history
                if document_id not in self.change_history:
                    self.change_history[document_id] = []

                self.change_history[document_id].append(
                    {
                        "timestamp": datetime.now(),
                        "field": field,
                        "old_value": old_value,
                        "new_value": new_value,
                        "reason": reason,
                    }
                )

        # Update metadata
        document["last_modified"] = datetime.now()
        document["status"] = "modified"

        # Store updated document
        self.documents[document_id] = document

        return document

    def propagate_changes(self, source_document_id: str) -> List[str]:
        """Find dependent documents and propagate changes"""
        affected_documents = []
        source_document = self.documents.get(source_document_id)

        if not source_document:
            return affected_documents

        # Simple dependency logic
        for doc_id, document in self.documents.items():
            if doc_id == source_document_id:
                continue

            # If document depends on PMP, propagate changes
            if source_document.get(
                "type"
            ) == "project_management_plan" and "pmp" in document.get(
                "dependencies", []
            ):
                # Update timeline if changed
                if "timeline" in source_document:
                    document["timeline"] = source_document["timeline"]
                    document["last_modified"] = datetime.now()
                    document["status"] = "auto_updated"
                    affected_documents.append(doc_id)

        return affected_documents


def demo_ai_documentation_assistant():
    """Main demo function"""
    print("🚀 AI Documentation Assistant - Simplified Demo")
    print("=" * 60)

    # Create demo project parameters
    project_params = {
        "project_name": "AI Documentation Demo",
        "product_type": "Software Application",
        "process_library": "PMBOK",
        "requirements": [
            "Automated document generation",
            "Workflow management",
            "Multi-format export",
            "Real-time collaboration",
        ],
        "operating_conditions": {
            "Environment": "Cloud-based AWS",
            "Users": "100+ concurrent users",
            "Availability": "99.9% uptime",
            "Performance": "< 2 seconds response time",
        },
        "team_members": [
            "Project Manager",
            "Technical Lead",
            "Senior Developer",
            "QA Lead",
            "Business Analyst",
        ],
        "timeline": "6 months",
    }

    # Initialize components
    doc_generator = SimpleDocumentGenerator()
    workflow_manager = SimpleWorkflowManager()
    dynamic_updater = SimpleDynamicUpdater()

    print("🔧 Step 1: Generating Project Documents...")
    # Generate documents
    documents = doc_generator.generate_project_documents(project_params)

    print(f"✅ Successfully generated {len(documents)} documents:")
    for doc_key, document in documents.items():
        print(f"   📄 {document['title']}")
        print(f"      ID: {document['id']}")
        print(f"      Type: {document['type']}")
        print(f"      Status: {document['status']}")
        print()

    print("🔄 Step 2: Creating Approval Workflows...")
    # Create workflows
    workflow_id = workflow_manager.create_approval_workflow(documents)
    print(f"✅ Created workflow with ID: {workflow_id}")

    # Check workflow status
    first_doc = list(documents.values())[0]
    status = workflow_manager.get_workflow_status(first_doc["id"])
    print(f"📊 Workflow status for {first_doc['title']}: {status['status']}")
    print(f"   Current stage: {status['current_stage']}")
    print(f"   Approvers: {', '.join(status['approvers'])}")
    print()

    print("🔄 Step 3: Testing Dynamic Updates...")
    # Register documents for updates
    dynamic_updater.register_documents(documents)

    # Update a document
    changes = {"timeline": "8 months", "status": "updated"}

    updated_doc = dynamic_updater.update_document(
        first_doc["id"], changes, "Timeline extension due to scope changes"
    )

    print(f"✅ Updated document: {updated_doc['title']}")
    print(f"   Status: {updated_doc['status']}")
    if "timeline" in updated_doc:
        print(f"   New timeline: {updated_doc['timeline']}")

    # Propagate changes
    affected_docs = dynamic_updater.propagate_changes(first_doc["id"])
    print(f"📤 Propagated changes to {len(affected_docs)} dependent documents")
    print()

    print("💾 Step 4: Saving Sample Documents...")
    # Create output directory
    os.makedirs("demo_output", exist_ok=True)

    # Save documents as markdown files
    for doc_key, document in documents.items():
        filename = f"demo_output/{document['id']}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(document["content"])
        print(f"📄 Saved: {filename}")

    print()
    print("=" * 60)
    print("🎉 Demo Completed Successfully!")

    print("\n📊 Summary:")
    print(f"   📄 Documents generated: {len(documents)}")
    print(f"   🔄 Workflow created: {workflow_id}")
    print(f"   📤 Change propagation: {len(affected_docs)} affected documents")
    print("   💾 Files saved in: demo_output/")

    print("\n🔧 Core Features Demonstrated:")
    print("   ✅ Automated document generation using templates")
    print("   ✅ Workflow management with approval tracking")
    print("   ✅ Dynamic updates with dependency propagation")
    print("   ✅ Document export and storage")

    print("\n🚀 Next Steps:")
    print("   • Install full dependencies for complete functionality")
    print("   • Add AI integration with OpenAI/LangChain")
    print("   • Implement web interface with FastAPI")
    print("   • Add database persistence")
    print("   • Integrate with email notifications")

    return documents, workflow_id


if __name__ == "__main__":
    demo_ai_documentation_assistant()
