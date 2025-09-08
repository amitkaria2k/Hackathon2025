"""
🏗️ Demo Script for USE CASE 2: Construction Project
"""

import json
import time


def demo_construction_project():
    """Demo script for construction project use case"""

    print("🏗️ STARTING DEMO: Construction Project")
    print("=" * 60)
    print("📋 Project: Office Building Construction")
    print("⏱️  Timeline: 18 months")
    print("👥 Team: Contractors, Architects, Engineers, City Officials")
    print("🏛️ Methodology: PRINCE2 for Construction")
    print()

    print("🎯 PHASE 1: Construction Document Generation (35 seconds)")
    print("-" * 50)

    construction_docs = [
        ("Project Charter", "Building specifications and stakeholder matrix"),
        ("Risk Management Plan", "Weather, equipment, regulatory risks"),
        ("Time Management Plan", "Foundation, structure, finishing phases"),
        ("Configuration Management", "Design document version control"),
        ("Communication Plan", "Multi-stakeholder coordination"),
        ("Safety Management Plan", "OSHA compliance and procedures"),
        ("Quality Management Plan", "Building codes and inspections"),
    ]

    for i, (doc, description) in enumerate(construction_docs, 1):
        time.sleep(3)
        print(f"✅ {i}/7 Generated: {doc}")
        print(f"    📝 {description}")

    print("\n🤖 AI-Enhanced Risk Analysis:")
    construction_risks = [
        "🌧️ Weather delays (30% probability, 2-week impact)",
        "🏗️ Equipment availability (25% probability, 1-week impact)",
        "🔨 Regulatory approval delays (20% probability, 3-week impact)",
        "👷 Workforce safety incidents (15% probability, high impact)",
        "💰 Material cost escalation (40% probability, budget impact)",
    ]

    for risk in construction_risks:
        time.sleep(1)
        print(f"⚠️ {risk}")

    print("\n🎯 PHASE 2: Multi-Stakeholder Workflows (25 seconds)")
    print("-" * 50)

    stakeholder_workflows = [
        ("Building Permits", "City Planning Department", "14 days SLA"),
        ("Structural Plans", "Licensed Engineer", "7 days review"),
        ("Safety Protocols", "Safety Inspector", "3 days approval"),
        ("Environmental Impact", "Environmental Agency", "21 days"),
        ("Design Changes", "Architect & Client", "5 days turnaround"),
        ("Material Orders", "Procurement Manager", "2 days processing"),
    ]

    for i, (item, approver, timeline) in enumerate(stakeholder_workflows, 1):
        time.sleep(2)
        print(f"🔄 {i}/6 Workflow: {item} → {approver} ({timeline})")

    print("\n📋 Multi-System Integration:")
    print("   🏛️ City permit system API connected")
    print("   🏗️ Contractor portal integration")
    print("   💼 Client approval dashboard")
    print("   🔍 Inspector scheduling system")

    print("\n🎯 PHASE 3: Change Order Simulation (20 seconds)")
    print("-" * 50)
    print("📝 Simulating: Adding 2 floors to building design")

    time.sleep(3)
    print("🔍 Analyzing structural impact...")

    time.sleep(2)
    print("📊 Change Impact Analysis:")
    print("   🏗️ Structural engineering: Additional foundation work required")
    print("   💰 Cost impact: +$2.8M (+18% budget increase)")
    print("   📅 Timeline impact: +4 months extension needed")
    print("   🏛️ Permits: New city approvals required")
    print("   👷 Resources: Additional crane time and workforce")

    time.sleep(3)
    print("\n🔄 Propagating changes across documents...")

    affected_construction_docs = [
        "Structural Plans - Foundation specifications updated",
        "Budget Plan - Cost estimates revised upward",
        "Timeline - Construction phases extended",
        "Permit Applications - Height variance request added",
        "Safety Plan - Updated for increased height",
        "Material Orders - Additional steel and concrete",
    ]

    for doc in affected_construction_docs:
        time.sleep(1.5)
        print(f"✅ Updated: {doc}")

    print("\n📧 Automatic notifications sent:")
    print("   🏛️ City Planning: Height variance application")
    print("   💼 Client: Budget and timeline impact")
    print("   🏗️ General Contractor: Resource adjustments")
    print("   👷 Safety Team: Updated safety protocols")

    print("\n🎯 PHASE 4: Compliance & Quality Assurance (15 seconds)")
    print("-" * 50)

    compliance_checks = [
        ("Building Codes", "✅ All local codes verified"),
        ("OSHA Safety", "✅ Safety protocols compliant"),
        ("Environmental", "✅ EPA requirements met"),
        ("Accessibility", "✅ ADA compliance verified"),
        ("Fire Safety", "✅ Fire department approved"),
        ("Structural", "✅ Engineering standards met"),
    ]

    for check, status in compliance_checks:
        time.sleep(1)
        print(f"{status} {check}")

    print("\n☁️ Document Distribution:")
    print("   📁 SharePoint: Construction document library updated")
    print("   📋 Jira: 6 approval tasks created with dependencies")
    print("   🗂️ Network: CAD files synced to \\\\server\\construction\\")
    print("   📧 Email: Stakeholders notified of change orders")

    print("\n🎯 DEMO COMPLETE - CONSTRUCTION VALUE")
    print("=" * 60)
    print("🏗️ Industry Compliance: PRINCE2 + construction standards")
    print("👥 Multi-Party Coordination: 6 stakeholder types managed")
    print("⚠️ Risk Mitigation: Proactive construction risk identification")
    print("📊 Change Control: Efficient change order processing")
    print("⏰ Time Savings: 2 weeks of planning reduced to 2 minutes")
    print("🔍 Quality Assurance: 100% compliance checking")

    return {
        "demo_duration": "2 minutes",
        "documents_generated": len(construction_docs),
        "stakeholder_workflows": len(stakeholder_workflows),
        "compliance_checks": len(compliance_checks),
        "estimated_time_saved": "2 weeks",
        "roi_percentage": "400%",
    }


if __name__ == "__main__":
    result = demo_construction_project()
    print(f"\n📊 Demo Results: {json.dumps(result, indent=2)}")
