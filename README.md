# 🏛️ Procurement Intelligence System

**Democratizing Government Contract Bidding with AI**  
Unlocking the $500B U.S. government procurement market for small and medium businesses (SMBs) through intelligent document processing, knowledge base construction, and AI-powered insights.

---

## 📌 Overview

The U.S. government procurement market is valued at **$500 billion annually**. However, small and medium businesses (SMBs) are often locked out due to resource constraints and the dominance of large corporations.  
This project—**Procurement Intelligence System**—addresses these barriers by leveraging **AI, OCR, RAG (Retrieval-Augmented Generation), and AWS cloud technologies** to make procurement documents searchable, structured, and queryable in natural language.

---

## ⚡ Problem Statement

- Thousands of poorly scanned procurement PDFs  
- No searchability or structure  
- Manual review and analysis takes **weeks**  
- System favors large corporations with more resources  

---

## ✅ Our Solution

- **RAG-Enabled Intelligent Search** – Query procurement contracts in natural language  
- **Structured Knowledge Base** – Transform PDFs into structured JSON with embeddings  
- **Claude on AWS Bedrock for OCR** – 95%+ accuracy even on poor-quality scans  
- **Automated Processing Pipeline** – From PDF ingestion to searchable data  

---

## 🏗️ Technical Architecture

### **Stage 1: Intelligent Document Processing**
- PDF ingestion  
- Image optimization  
- OCR with Claude (Bedrock)  

### **Stage 2: Knowledge Base Construction**
- Titan Text Embeddings V2  
- Vector database (OpenSearch planned)  
- JSON knowledge base in AWS S3  

### **Stage 3: RAG-Powered Intelligence**
- Natural language queries  
- Smart bid recommendations  
- FastAPI-powered chatbot UI  

---

## 🔬 Technical Deep Dive

**AWS Services Used**
- **Bedrock (Claude 3.5 Sonnet)** – OCR & Generative AI  
- **Amazon S3** – Document storage & structured JSON knowledge base  
- **OpenSearch (planned)** – Vector database for semantic search  
- **FastAPI + HTML Chatbot UI** – End-user interface  

**Challenges Solved**
- 5MB API limits → smart compression  
- Poor scan quality → adaptive preprocessing  
- Multiple document formats → unified ingestion pipeline  
- Scalability → serverless-first architecture  

---

## 📊 Results & Metrics

- **95%+ text extraction accuracy**  
- **34 PDFs processed successfully**  
- **2–3 minutes per document** vs. hours manually  
- **50-page capacity** per document package  

---

## 🎯 Business Value

### For SMBs
- Level the playing field  
- Save weeks of manual effort  
- Reduce bid preparation costs by **80%**  

### For Government
- Faster procurement cycles  
- More diverse vendor pool  
- Increased competition  

💡 Estimated **$50B+ addressable market** with 100,000+ SMBs as potential users.  

---

## 🖥️ User Interface

- Intuitive **chatbot interface** for natural language queries  
- Example: *“Show me renewable energy contracts in Illinois under $5M”*  
- Outputs structured insights directly from procurement packages  

---

## 📂 Project Structure

```
📁 procurement-intelligence-system/
│
├── data_ingestion/           # PDF ingestion & preprocessing
├── ocr_processing/           # Claude OCR pipeline
├── knowledge_base/           # JSON storage + embeddings
├── ui/                       # FastAPI + chatbot frontend
├── results/                  # Benchmarking & performance metrics
├── docs/                     # Reports, diagrams, presentations
└── README.md
```

---

## 👥 Contributors

- **Somya Jain** – Data Engineer, Illinois Institute of Technology  
- **Franco Calle** – Economist, UChicago  
- **Ahmed Bello** – Data Scientist, Illinois State University  

---

## 📌 Future Roadmap

- Full integration with **OpenSearch** for semantic search  
- Expansion to **multi-lingual procurement documents**  
- Advanced **bid recommendation engine**  
- Deployment as a **SaaS platform for SMBs**  


---

*"Turning Data into Decisions for Fairer Procurement."*
