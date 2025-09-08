"""
🎯 Demo Script for USE CASE 1: Software Development Project
"""

import json
import time


def demo_software_project():
    """Demo script for software development project use case"""

    print("🚀 STARTING DEMO: Software Development Project")
    print("=" * 60)
    print("📋 Project: E-commerce Platform Development")
    print("⏱️  Timeline: 6 months → 8 months (change simulation)")
    print("👥 Team: 12 developers, 3 testers, 2 designers, 1 PM")
    print()

    # Simulate project parameters
    project_data = {
        "project_name": "E-commerce Platform Development",
        "duration_months": 6,
        "team_size": 18,
        "budget": 850000,
        "client": "Retail Corp Inc.",
        "methodology": "Agile",
        "technology_stack": ["React", "Node.js", "PostgreSQL", "AWS"],
        "risk_tolerance": "Medium",
    }

    print("🎯 PHASE 1: Document Generation (30 seconds)")
    print("-" * 40)

    # Simulate document generation
    documents = [
        "Project Management Plan",
        "Project Charter",
        "Risk Management Plan",
        "Technical Specifications",
        "Time Management Plan",
        "Communication Plan",
    ]

    for i, doc in enumerate(documents, 1):
        time.sleep(2)  # Simulate processing time
        print(f"✅ {i}/6 Generated: {doc}")

    print("\n📊 Generated Documents Summary:")
    print("   📄 Project Management Plan: 45 pages")
    print("   📋 Project Charter: 8 pages")
    print("   ⚠️ Risk Management Plan: 12 pages (15 risks identified)")
    print("   🔧 Technical Specifications: 32 pages")
    print("   📅 Time Management Plan: 18 pages (7 phases, 45 tasks)")
    print("   💬 Communication Plan: 10 pages (8 stakeholders)")

    print("\n🎯 PHASE 2: Workflow Creation (15 seconds)")
    print("-" * 40)

    # Simulate workflow creation
    workflows = [
        ("Project Charter", "CEO Approval", "High Priority"),
        ("Technical Specs", "Tech Lead Review", "Medium Priority"),
        ("Budget Plan", "CFO Approval", "High Priority"),
        ("Risk Assessment", "Risk Committee", "Medium Priority"),
        ("Timeline", "Stakeholder Review", "Medium Priority"),
        ("Communication Plan", "HR Director", "Low Priority"),
    ]

    for i, (doc, assignee, priority) in enumerate(workflows, 1):
        time.sleep(1)
        print(f"🔄 {i}/6 Workflow: {doc} → {assignee} ({priority})")

    print("\n📋 Jira Integration:")
    print("   📋 6 Jira tickets created")
    print("   👥 Assignees notified via email")
    print("   📊 Dashboard updated with approval status")

    print("\n🎯 PHASE 3: Change Management Demo (20 seconds)")
    print("-" * 40)
    print("📝 Simulating change: Timeline extension from 6 to 8 months")

    time.sleep(3)
    print("🔍 Analyzing impact...")

    time.sleep(2)
    print("📊 Impact Analysis Results:")
    print("   💰 Budget increase: $850K → $1.1M (+29%)")
    print("   📅 Milestones affected: 5 out of 7")
    print("   👥 Resource allocation: Updated")
    print("   ⚠️ New risks identified: 3 additional")

    time.sleep(3)
    print("\n🔄 Propagating changes...")
    affected_docs = [
        "Project Management Plan - Timeline section updated",
        "Budget Plan - Cost estimates revised",
        "Risk Management Plan - 3 new risks added",
        "Resource Plan - Allocation extended",
        "Communication Plan - Extended timeline communicated",
    ]

    for doc in affected_docs:
        time.sleep(1)
        print(f"✅ Updated: {doc}")

    print("\n📧 Re-approval notifications sent to:")
    print("   👤 CEO (Project Charter - budget increase)")
    print("   👤 CFO (Budget Plan - significant change)")
    print("   👤 Stakeholders (Timeline impact notification)")

    print("\n🎯 PHASE 4: Integration & Export (15 seconds)")
    print("-" * 40)

    integrations = [
        ("SharePoint", "All documents uploaded to project site"),
        ("Jira", "6 approval tasks updated with new timelines"),
        ("Network Folder", "PDF exports saved to \\\\server\\projects\\"),
        ("Email", "Automated notifications sent to 12 stakeholders"),
        ("Dashboard", "Real-time status updated"),
    ]

    for system, action in integrations:
        time.sleep(1.5)
        print(f"☁️ {system}: {action}")

    print("\n🎯 DEMO COMPLETE - VALUE DEMONSTRATED")
    print("=" * 60)
    print("⏰ Time Savings: 3 days reduced to 1.5 minutes")
    print("📏 Consistency: 100% compliance with company standards")
    print("🔍 Traceability: Complete audit trail maintained")
    print("⚡ Efficiency: Automatic change propagation")
    print("🤖 AI Enhancement: Smart risk identification")
    print("🔗 Integration: Seamless system connectivity")

    return {
        "demo_duration": "1.5 minutes",
        "documents_generated": len(documents),
        "workflows_created": len(workflows),
        "integrations_completed": len(integrations),
        "estimated_time_saved": "3 days",
        "roi_percentage": "300%",
    }


if __name__ == "__main__":
    result = demo_software_project()
    print(f"\n📊 Demo Results: {json.dumps(result, indent=2)}")
