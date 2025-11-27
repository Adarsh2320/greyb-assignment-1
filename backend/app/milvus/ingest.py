from pymilvus import connections, Collection
from ..services.embedding_service import embed_text


def insert_sample_data():
    connections.connect(alias="default", host="localhost", port="19530")
    collection = Collection("papers")

    sample_docs = [
        {
            "id": 1,
            "title": "Deep Learning for Image Recognition",
            "abstract": "This paper explores deep learning models applied to image recognition.",
            "type": "Research",
            "year": 2021,
            "score": 0.85,
            "citations": 23
        },
        {
            "id": 2,
            "title": "Survey of Machine Learning Techniques",
            "abstract": "A comprehensive survey of machine learning algorithms and practices.",
            "type": "Survey",
            "year": 2020,
            "score": 0.78,
            "citations": 40
        },
        {
            "id": 3,
            "title": "Blockchain and Security",
            "abstract": "A study of blockchain's role in improving cybersecurity.",
            "type": "Research",
            "year": 2022,
            "score": 0.82,
            "citations": 15
        },
        {
            "id": 4,
            "title": "5G Communications: Architecture and Reliability",
            "abstract": "This paper discusses technologies enabling 5G communication networks.",
            "type": "Review",
            "year": 2019,
            "score": 0.80,
            "citations": 33
        },
        {
            "id": 5,
            "title": "AI Ethics and Responsible Development",
            "abstract": "An analysis of ethical considerations in AI systems.",
            "type": "Review",
            "year": 2021,
            "score": 0.88,
            "citations": 12
        },
        {
            "id": 6,
            "title": "Natural Language Processing Advances",
            "abstract": "Exploring recent advances in NLP techniques and applications.",
            "type": "Research",
            "year": 2020,
            "score": 0.83,
            "citations": 27
        },
        {
            "id": 7,
            "title": "Quantum Computing: Principles and Applications",
            "abstract": "An introduction to quantum computing and its potential applications.",
            "type": "Survey",
            "year": 2022,
            "score": 0.79,
            "citations": 18
        },
        {
            "id": 8,
            "title": "Cyber-Physical Systems Security",
            "abstract": "A review of security challenges in cyber-physical systems.",
            "type": "Review",
            "year": 2019,
            "score": 0.77,
            "citations": 29
        },
        {
            "id": 9,
            "title": "Edge Computing: Concepts and Challenges",
            "abstract": "This paper discusses the concepts and challenges of edge computing.",
            "type": "Research",
            "year": 2021,
            "score": 0.91,
            "citations": 22
        },
        {
            "id": 10,
            "title": "Big Data Analytics Techniques",
            "abstract": "An overview of big data analytics methods and tools.",
            "type": "Survey",
            "year": 2020,
            "score": 1.06,
            "citations": 35
        },
        {
            "id": 11,
            "title": "Internet of Things: Security and Privacy",
            "abstract": "A study on security and privacy issues in IoT devices.",
            "type": "Research",
            "year": 2022,
            "score": 0.89,
            "citations": 14
        },
        {
            "id": 12,
            "title": "Augmented Reality: Technologies and Applications",
            "abstract": "Exploring technologies behind augmented reality and its applications.",
            "type": "Review",
            "year": 2019,
            "score": 0.76,
            "citations": 31
        }, 
        {
            "id": 13,
            "title": "Autonomous Vehicles: Challenges and Opportunities",
            "abstract": "An analysis of the challenges and opportunities in autonomous vehicle technology.",
            "type": "Survey",
            "year": 2021,
            "score": 0.84,
            "citations": 20
        },
        {
            "id": 14,
            "title": "Cloud Computing Security Issues",
            "abstract": "A review of security issues in cloud computing environments.",
            "type": "Research",
            "year": 2020,
            "score": 0.81,
            "citations": 28
        },
        {
            "id": 15,
            "title": "Human-Computer Interaction Trends",
            "abstract": "Exploring recent trends in human-computer interaction research.",
            "type": "Review",
            "year": 2022,
            "score": 0.87,
            "citations": 16
        },
        {
            "id": 16,
            "title": "Data Mining Techniques and Applications",
            "abstract": "An overview of data mining techniques and their applications in various fields.",
            "type": "Survey",
            "year": 2019,
            "score": 0.75,
            "citations": 30
        },
        {
            "id": 17,
            "title": "Robotics: Current Trends and Future Directions",
            "abstract": "A study on current trends in robotics and potential future developments.",
            "type": "Research",
            "year": 2021,
            "score": 0.90,
            "citations": 21
        },
        {
            "id": 18,
            "title": "Virtual Reality: Systems and Applications",
            "abstract": "Exploring virtual reality systems and their various applications.",
            "type": "Review",
            "year": 2020,
            "score": 0.82,
            "citations": 26
        },
        {
            "id": 19,
            "title": "Social Media Analytics",
            "abstract": "An analysis of social media data for insights and trends.",
            "type": "Survey",
            "year": 2022,
            "score": 0.78,
            "citations": 19
        },
        {
            "id": 20,
            "title": "Wearable Technology: Innovations and Challenges",
            "abstract": "A review of innovations in wearable technology and associated challenges.",
            "type": "Research",
            "year": 2019,
            "score": 0.74,
            "citations": 32
        }
    ]

    ids = []
    titles = []
    abstracts = []
    types = []
    years = []
    scores = []
    citations = []
    cluster_ids = []       # NEW
    embeddings = []

    for doc in sample_docs:
        ids.append(int(doc["id"]))
        titles.append(doc["title"])
        abstracts.append(doc["abstract"])
        types.append(doc["type"])
        years.append(doc["year"])
        scores.append(doc["score"])
        citations.append(doc["citations"])

        cluster_ids.append(-1)   # default

        vec = embed_text(doc["abstract"])
        embeddings.append(vec)

    data = [
        ids,
        titles,
        abstracts,
        types,
        years,
        scores,
        citations,
        cluster_ids,      # 8th
        embeddings        # 9th
    ]

    result = collection.insert(data)
    collection.flush()

    print("Sample data inserted.")
    print(result)
