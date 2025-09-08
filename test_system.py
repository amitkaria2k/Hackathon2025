"""
Test script to verify the AI Documentation Assistant functionality
"""

import asyncio
import os
import sys

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from src.agents.document_generator import DocumentGeneratorAgent
from src.agents.dynamic_updater import DynamicUpdaterAgent
from src.agents.workflow_manager import WorkflowManagerAgent


class ProjectParameters:
    def __init__(self):
        self.project_name = "AI Documentation Demo"
        self.product_type = "Software Application"
        self.process_library = "PMBOK"
        self.requirements = [
            "Automated document generation",
            "Workflow management",
            "Multi-format export",
            "Real-time collaboration",
        ]
        self.operating_conditions = {
            "Environment": "Cloud-based AWS",
            "Users": "100+ concurrent users",
            "Availability": "99.9% uptime",
            "Performance": "< 2 seconds response time",
        }
        self.team_members = [
            "Project Manager",
            "Technical Lead",
            "Senior Developer",
            "QA Lead",
            "Business Analyst",
        ]
        self.timeline = "6 months"


async def test_document_generation():
    """Test the document generation functionality"""
    print("🔧 Testing Document Generation...")

    # Initialize the document generator
    doc_generator = DocumentGeneratorAgent()

    # Create test project parameters
    params = ProjectParameters()

    try:
        # Generate documents
        documents = await doc_generator.generate_project_documents(params)

        print(f"✅ Successfully generated {len(documents)} documents:")
        for doc_key, document in documents.items():
            print(f"   📄 {document['title']} (ID: {document['id']})")

        return documents

    except Exception as e:
        print(f"❌ Document generation failed: {str(e)}")
        return None


async def test_workflow_management(documents):
    """Test the workflow management functionality"""
    print("\n🔄 Testing Workflow Management...")

    if not documents:
        print("❌ No documents to create workflows for")
        return None

    # Initialize workflow manager
    workflow_manager = WorkflowManagerAgent()

    try:
        # Create approval workflow
        workflow_id = await workflow_manager.create_approval_workflow(documents)
        print(f"✅ Created workflow with ID: {workflow_id}")

        # Test getting workflow status for first document
        first_doc = list(documents.values())[0]
        status = await workflow_manager.get_workflow_status(first_doc["id"])
        print(f"📊 Workflow status for {first_doc['title']}: {status['status']}")

        return workflow_id

    except Exception as e:
        print(f"❌ Workflow management failed: {str(e)}")
        return None


async def test_dynamic_updates(documents):
    """Test the dynamic update functionality"""
    print("\n🔄 Testing Dynamic Updates...")

    if not documents:
        print("❌ No documents to update")
        return

    # Initialize dynamic updater
    updater = DynamicUpdaterAgent()

    # Register documents with the updater
    updater.register_documents(documents)

    try:
        # Test updating a document
        first_doc = list(documents.values())[0]

        changes = {"timeline": "8 months", "status": "updated"}

        updated_doc = await updater.update_document(
            first_doc["id"], changes, "Timeline extension due to scope changes"
        )

        print(f"✅ Updated document: {updated_doc['title']}")

        # Test propagating changes
        affected_docs = await updater.propagate_changes(first_doc["id"])
        print(f"📤 Propagated changes to {len(affected_docs)} dependent documents")

        # Test consistency validation
        inconsistencies = await updater.validate_document_consistency()
        if inconsistencies:
            print(f"⚠️  Found {len(inconsistencies)} inconsistencies")
        else:
            print("✅ All documents are consistent")

    except Exception as e:
        print(f"❌ Dynamic updates failed: {str(e)}")


async def test_export_functionality(documents):
    """Test document export functionality"""
    print("\n📤 Testing Document Export...")

    if not documents:
        print("❌ No documents to export")
        return

    doc_generator = DocumentGeneratorAgent()

    # Test exporting first document in different formats
    first_doc = list(documents.values())[0]
    doc_id = first_doc["id"]

    # Store the document in the generator (simulate)
    doc_generator.generated_documents[doc_id] = first_doc

    formats = ["pdf", "docx", "markdown"]

    for fmt in formats:
        try:
            file_path = await doc_generator.export_document(doc_id, fmt)
            print(f"✅ Exported {fmt.upper()}: {file_path}")
        except Exception as e:
            print(f"❌ Export to {fmt.upper()} failed: {str(e)}")


async def main():
    """Main test function"""
    print("🚀 Starting AI Documentation Assistant Tests")
    print("=" * 50)

    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("exports", exist_ok=True)

    # Test document generation
    documents = await test_document_generation()

    # Test workflow management
    workflow_id = await test_workflow_management(documents)

    # Test dynamic updates
    await test_dynamic_updates(documents)

    # Test export functionality
    await test_export_functionality(documents)

    print("\n" + "=" * 50)
    print("🎉 All tests completed!")

    if documents:
        print("\n📊 Test Results Summary:")
        print(f"   📄 Documents generated: {len(documents)}")
        print(f"   🔄 Workflow ID: {workflow_id}")
        print("   💾 Files saved in: exports/")
        print("   🗄️  Database created: data/")

        print("\n📋 Generated Documents:")
        for doc_key, document in documents.items():
            print(f"   • {document['title']}")


if __name__ == "__main__":
    asyncio.run(main())
