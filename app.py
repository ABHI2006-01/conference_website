import os
from flask import Flask, render_template, request

app = Flask(__name__)

# Category mapping
CATEGORIES = {
    1: "AI & Data Engineering",
    2: "Cloud Infrastructure & Modernization"
}

# Speakers data
SPEAKERS = {
    "sarah_chen": {
        "first_name": "Sarah",
        "last_name": "Chen",
        "linkedin_url": "https://www.linkedin.com/in/sarah-chen-ai-gcp"
    },
    "marcus_vance": {
        "first_name": "Marcus",
        "last_name": "Vance",
        "linkedin_url": "https://www.linkedin.com/in/marcus-vance-cloud-dev"
    },
    "priya_sharma": {
        "first_name": "Priya",
        "last_name": "Sharma",
        "linkedin_url": "https://www.linkedin.com/in/priya-sharma-db-scale"
    },
    "alex_mercer": {
        "first_name": "Alex",
        "last_name": "Mercer",
        "linkedin_url": "https://www.linkedin.com/in/alex-mercer-serverless"
    },
    "john_doe": {
        "first_name": "John",
        "last_name": "Doe",
        "linkedin_url": "https://www.linkedin.com/in/john-doe-devops-gcp"
    },
    "elena_rostova": {
        "first_name": "Elena",
        "last_name": "Rostova",
        "linkedin_url": "https://www.linkedin.com/in/elena-rostova-data-analytics"
    },
    "david_kim": {
        "first_name": "David",
        "last_name": "Kim",
        "linkedin_url": "https://www.linkedin.com/in/david-kim-k8s-gke"
    },
    "sarah_jenkins": {
        "first_name": "Sarah",
        "last_name": "Jenkins",
        "linkedin_url": "https://www.linkedin.com/in/sarah-jenkins-gcp-security"
    },
    "carlos_mendez": {
        "first_name": "Carlos",
        "last_name": "Mendez",
        "linkedin_url": "https://www.linkedin.com/in/carlos-mendez-iac-gitops"
    }
}

# 10 Talks Data (Schedule expanded from 8 to 10 talks)
TALKS = [
    {
        "id": 1,
        "title": "Building Intelligent Agents with Vertex AI Agent Builder",
        "speakers": [SPEAKERS["sarah_chen"], SPEAKERS["marcus_vance"]],
        "category": 1,
        "description": "Learn how to build, deploy, and monitor enterprise-grade GenAI agents using Vertex AI Agent Builder. We will cover grounding with enterprise data, setting up tool calling, and orchestrating complex multi-agent flows.",
        "start_time": "09:00 AM",
        "end_time": "09:40 AM"
    },
    {
        "id": 2,
        "title": "Cloud Spanner: Architecting Multi-Region Databases at Global Scale",
        "speakers": [SPEAKERS["priya_sharma"]],
        "category": 2,
        "description": "Explore how Cloud Spanner provides external consistency, high availability (99.999%), and horizontal scaling across multiple regions. This talk deep-dives into database schemas, query optimization, and transaction mechanics.",
        "start_time": "09:40 AM",
        "end_time": "10:20 AM"
    },
    # Coffee Break 1 (Morning): 10:20 AM - 10:35 AM
    {
        "id": 3,
        "title": "Serverless Microservices at Scale with Cloud Run and Eventarc",
        "speakers": [SPEAKERS["alex_mercer"], SPEAKERS["john_doe"]],
        "category": 2,
        "description": "Discover how to build highly responsive, asynchronous architectures using Cloud Run and event-driven triggers via Eventarc. Learn scaling patterns, cold-start mitigations, and cost-optimization strategies.",
        "start_time": "10:35 AM",
        "end_time": "11:15 AM"
    },
    {
        "id": 4,
        "title": "Real-Time Streaming Analytics using BigQuery and Dataflow",
        "speakers": [SPEAKERS["elena_rostova"]],
        "category": 1,
        "description": "Dive deep into stream ingestion pipelines. We will build a live streaming dashboard using Pub/Sub, process events on-the-fly with Dataflow, and run low-latency SQL queries over petabytes of data directly in BigQuery.",
        "start_time": "11:15 AM",
        "end_time": "11:55 AM"
    },
    {
        "id": 5,
        "title": "FinOps on GCP: Maximizing Cloud Value with Recommenders and Billing Export",
        "speakers": [SPEAKERS["priya_sharma"]],
        "category": 2,
        "description": "Learn to design a modern FinOps capability on Google Cloud. We will explore BigQuery billing export schemas, building dashboards for anomaly detection, and automating cost savings using Recommender APIs.",
        "start_time": "11:55 AM",
        "end_time": "12:35 PM"
    },
    # Lunch Break (60 mins): 12:35 PM - 01:35 PM
    {
        "id": 6,
        "title": "Optimizing GKE Autopilot for Multi-Tenant Kubernetes Clusters",
        "speakers": [SPEAKERS["david_kim"]],
        "category": 2,
        "description": "Get practical blueprints for structuring multi-tenant GKE clusters with Autopilot. We will focus on namespace isolation, network policies, budget management, and auto-scaling workloads efficiently.",
        "start_time": "01:35 PM",
        "end_time": "02:15 PM"
    },
    {
        "id": 7,
        "title": "Implementing Zero-Trust Architectures on GCP with BeyondCorp",
        "speakers": [SPEAKERS["sarah_jenkins"], SPEAKERS["marcus_vance"]],
        "category": 2,
        "description": "Secure your enterprise assets on Google Cloud. This session details how to configure BeyondCorp Enterprise, Identity-Aware Proxy (IAP), and Access Context Manager to implement a secure, zero-trust perimeter.",
        "start_time": "02:15 PM",
        "end_time": "02:55 PM"
    },
    {
        "id": 8,
        "title": "Graph Databases on GCP: Building Knowledge Graphs with FalkorDB & Vertex AI",
        "speakers": [SPEAKERS["carlos_mendez"]],
        "category": 1,
        "description": "Discover how knowledge graphs supercharge GenAI. This session walks through running FalkorDB on Compute Engine/GKE, loading graph data, and integrating it with Vertex AI Gemini models for GraphRAG use cases.",
        "start_time": "02:55 PM",
        "end_time": "03:35 PM"
    },
    # Coffee Break 2 (Afternoon): 03:35 PM - 03:50 PM
    {
        "id": 9,
        "title": "Supercharging Applications with Gemini 1.5 Pro and Vector Search",
        "speakers": [SPEAKERS["sarah_chen"]],
        "category": 1,
        "description": "Discover the 2-million token context window of Gemini 1.5 Pro and learn how to pair it with Vertex AI Vector Search. Learn how to implement semantic search, Retrieval-Augmented Generation (RAG), and multimodal processing.",
        "start_time": "03:50 PM",
        "end_time": "04:30 PM"
    },
    {
        "id": 10,
        "title": "Scaling GCP Infrastructure with Terraform and Cloud Build GitOps",
        "speakers": [SPEAKERS["carlos_mendez"]],
        "category": 2,
        "description": "Learn to manage enterprise environments declaratively. We will build a complete GitOps workflow that uses Terraform for resource definition and Cloud Build to run continuous deployment and security validation checks.",
        "start_time": "04:30 PM",
        "end_time": "05:10 PM"
    }
]

# Lunch Break Info (60 minutes)
LUNCH_BREAK = {
    "title": "Lunch Break & Networking",
    "description": "Enjoy a catered lunch and network with other developers and speakers in the main exhibition hall.",
    "start_time": "12:35 PM",
    "end_time": "01:35 PM",
    "duration": 60
}

# Coffee Breaks
COFFEE_BREAKS = [
    {
        "title": "Morning Coffee & Networking",
        "start_time": "10:20 AM",
        "end_time": "10:35 AM"
    },
    {
        "title": "Afternoon Coffee Break",
        "start_time": "03:35 PM",
        "end_time": "03:50 PM"
    }
]

@app.route("/")
def home():
    # Retrieve query parameters for search/filtering
    search_query = request.args.get("q", "").strip().lower()
    category_filter = request.args.get("category", "")
    
    filtered_talks = []
    
    for talk in TALKS:
        match_search = False
        match_category = False
        
        # 1. Category Filter Check
        if not category_filter or category_filter == "all":
            match_category = True
        elif category_filter.isdigit() and talk["category"] == int(category_filter):
            match_category = True
            
        # 2. Search Text Check (title, description, or speaker names)
        if not search_query:
            match_search = True
        else:
            # Check title & description
            if search_query in talk["title"].lower() or search_query in talk["description"].lower():
                match_search = True
            # Check speakers
            for speaker in talk["speakers"]:
                fullname = f"{speaker['first_name']} {speaker['last_name']}".lower()
                if search_query in fullname:
                    match_search = True
        
        # Add talk if both matches are true
        if match_category and match_search:
            filtered_talks.append(talk)
            
    # Inject breaks into the schedule list for rendering
    schedule_items = []
    
    is_filtered = bool(search_query or (category_filter and category_filter != "all"))
    
    for talk in TALKS:
        # Check if this talk is in the filtered list
        is_talk_included = any(ft["id"] == talk["id"] for ft in filtered_talks)
        
        if is_talk_included:
            schedule_items.append({
                "type": "talk",
                "data": talk,
                "time": f"{talk['start_time']} - {talk['end_time']}"
            })
            
        # Insert breaks if we are showing the full schedule
        if not is_filtered:
            if talk["id"] == 2:
                schedule_items.append({
                    "type": "break",
                    "title": COFFEE_BREAKS[0]["title"],
                    "time": f"{COFFEE_BREAKS[0]['start_time']} - {COFFEE_BREAKS[0]['end_time']}",
                    "icon": "coffee"
                })
            elif talk["id"] == 5:
                schedule_items.append({
                    "type": "lunch",
                    "title": LUNCH_BREAK["title"],
                    "description": LUNCH_BREAK["description"],
                    "time": f"{LUNCH_BREAK['start_time']} - {LUNCH_BREAK['end_time']}",
                    "duration": LUNCH_BREAK["duration"],
                    "icon": "utensils"
                })
            elif talk["id"] == 8:
                schedule_items.append({
                    "type": "break",
                    "title": COFFEE_BREAKS[1]["title"],
                    "time": f"{COFFEE_BREAKS[1]['start_time']} - {COFFEE_BREAKS[1]['end_time']}",
                    "icon": "coffee"
                })

    return render_template(
        "index.html",
        schedule_items=schedule_items,
        categories=CATEGORIES,
        search_query=search_query,
        category_filter=category_filter,
        is_filtered=is_filtered,
        total_talks_count=len(filtered_talks)
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
