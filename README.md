# SkyCast Pro: Atmospheric Intelligence Agent

SkyCast Pro is a next-generation weather reporting application that combines real-time meteorological data with advanced generative intelligence. Instead of just showing numbers, it provides a comprehensive AI-generated weather analysis using the latest Google Gemini models.

## Key Features

*   **Intelligence Feed**: AI-generated weather reports that interpret local conditions with human-like reasoning.
*   **Real-time Data**: Fetches live weather conditions via the `wttr.in` network.
*   **Modern Agentic Backend**: Built with the latest LangChain 2026/LangGraph pattern for robust agent reliability.
*   **Premium UI**: A sleek, professional dark-mode interface with glassmorphism and smooth animations.

---

## Technology Stack

### **Frontend**
*   **Framework**: Next.js 15+ (App Router)
*   **Styling**: Tailwind CSS 4.x
*   **Components**: Shadcn/UI (Radix UI)

### **Backend**
*   **Framework**: FastAPI (Python 3.13+)
*   **AI Engine**: LangChain (Agentic Graph framework)
*   **Model**: Google Gemini 2.5 Flash
*   **Provider**: `langchain-google-genai`

---

## ⚙️ Installation & Setup

### **1. Backend Setup**
1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Configure environment variables:
    *   Create a `.env` file in the `backend` folder.
    *   Add your Gemini API Key from [Google AI Studio](https://aistudio.google.com/app/apikey).
    ```env
    GOOGLE_API_KEY=your_gemini_api_key_here
    ```
4.  Run the server:
    ```bash
    uvicorn main:app --host 0.0.0.0 --port 8001 --reload
    ```

### **2. Frontend Setup**
1.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    pnpm install
    ```
3.  Run the development server:
    ```bash
    pnpm dev
    ```
4.  Access the UI at `http://localhost:3000`.

---

## ⚡ Portfolio Context
This project was built to demonstrate:
1.  **AI Integration**: How to use modern LLMs (Gemini 2.x) to augment standard data feeds.
2.  **Agentic Architecture**: Implementing LangChain's graph-based agents for complex task handling.
3.  **Modern Web Design**: Crafting a professional, high-performance interface with dark-mode first principles.

---

**Developed as a Technical Showcase for Advanced Agentic Coding.**
