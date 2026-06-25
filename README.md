# 🛡️ InstaTrust: AI-Powered Instagram Fraud Analyzer

InstaTrust is a cutting-edge social media security platform designed to detect fraudulent Instagram profiles and engagement patterns. By leveraging **Machine Learning (Random Forest)**, **Large Language Models (Llama 3)**, and real-world **Kaggle Analytics Data**, InstaTrust provides users with a deep, data-driven "Trust Score" for any analyzed account.

---

## 🚀 Key Features

- **Dynamic Data Analysis**: Directly integrates with real-world Instagram analytics datasets (29,000+ records) to provide actual engagement metrics.
- **AI Verdict Engine**: Uses **Groq Cloud (Llama 3.1)** to generate professional, context-aware fraud risk explanation reports.
- **Interactive Bento Dashboard**: 
    - **Risk Meter**: Visualized safety gauge through animated SVG.
    - **Interaction Mix**: Breakdown of social interaction types (Likes vs Shares vs Saves).
    - **Conversion Funnel**: Visualizes post flow from reach to profile visits.
    - **Radar Profile**: 5-dimensional signal map (Engagement, Reach Quality, Bio Safety, etc.).
    - **Network Audit Trail**: Live, time-synced logs of security signals and anomalies.
- **Relative Benchmarking**: Compares every account against its specific content category (e.g., Technology vs Beauty) for more accurate performance verdicts.
- **Reporting & Sharing**: Integrated Web Share API and PDF Report download (via Browser Print).

---

## 🛠️ Tech Stack

- **Frontend**: Next.js 15, React 19, TailwindCSS, Framer Motion, Lucide Icons, Recharts.
- **Backend**: FastAPI (Python), Pandas, Scikit-Learn, Joblib, Uvicorn.
- **AI/ML**: RandomForestClassifier (Supervised Learning), Llama 3.1 (LLM Analysis).

---

## ⚙️ Setup Instructions

### 1. Prerequisite Checklist
- **Python 3.10+**
- **Node.js 18+**
- **Groq API Key** (Get one for free at [Groq Console](https://console.groq.com/))

### 2. Backend Setup
1. Open your terminal in the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # source venv/bin/activate # Mac/Linux
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure your `.env` file:
   - Create a file named `.env` in the `backend` folder.
   - Add your API key: `GROQ_API_KEY=your_actual_key_here`
5. Run the server:
   ```bash
   python main.py
   ```
   *The API will be live at `http://localhost:8000`*

### 3. Frontend Setup
1. Open a new terminal in the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install Node packages:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   *The dashboard will be available at `http://localhost:3000`*

---

## 📂 Project Structure

```bash
📦 instatrust
 ┣ 📂 backend
 ┃ ┣ 📂 data           # Source datasets (Kaggle CSVs)
 ┃ ┣ 📂 ml             # ML Models (.pkl) and training scripts
 ┃ ┣ 📂 routers        # FastAPI endpoint definitions
 ┃ ┣ 📂 services       # Business logic (DatasetService, LLMExplainer, etc.)
 ┃ ┣ 📜 main.py        # Application entry point
 ┃ ┗ 📜 .env           # Secrets and API keys
 ┣ 📂 frontend
 ┃ ┣ 📂 src
 ┃ ┃ ┣ 📂 app          # Next.js App Router (Pages)
 ┃ ┃ ┣ 📂 components   # Reusable UI Blocks (Bento Grid components)
 ┃ ┃ ┗ 📂 styles       # Global CSS and Design System
 ┃ ┗ 📜 package.json
 ┗ 📜 README.md
```

---

## 🔍 How to Use

1. Start both the Backend and Frontend servers.
2. Visit `http://localhost:3000` in your browser.
3. Enter a valid **Post ID** from the dataset (e.g., `IG0000001` or `IG0000009`) in the search field.
4. Watch the **Live Scanning Log** process the data in real-time.
5. Explore the interactive reports, share findings, or download the PDF verdict!

---

## 🤖 Machine Learning Model & Training

InstaTrust uses a **Random Forest Classifier** to distinguish between authentic and suspicious engagement patterns.

### How the Model Works:
- **Feature Extraction**: The system extracts relative metrics such as `er_quality` (Engagement Rate vs. Category Average) and `reach_like_ratio`.
- **Anomaly Detection**: It looks for patterns like high likes with extremely low reach or suspicious interaction density.
- **Supervised Learning**: The model is trained to recognize these signatures and provide a "Fraud Probability" score.

### Training the Model:
If you want to re-train the model on a new or updated dataset:
1. Ensure your dataset is at `backend/data/dataset/instagram analytics_26.csv`.
2. Activate the virtual environment in the `backend` folder.
3. Run the training script:
   ```bash
   python ml/train_model.py
   ```
4. The script will generate a new `ml/fraud_classifier.pkl` and `ml/feature_names.joblib` which the API will automatically use.

---

## 🛡️ License
Distributed under the MIT License. View `LICENSE` for more information.

---

## 📖 Detailed Project Setup Guide (From Scratch)

If you are setting up this project for the first time after cloning from GitHub, follow this step-by-step guide.

### Step 1: Clone the Repository
Open your terminal or command prompt and clone the repository to your local machine:
```bash
git clone <your-github-repo-url>
cd instatrust
```

### Step 2: Backend Setup (FastAPI & Machine Learning)
The backend is powered by Python and requires a virtual environment to manage dependencies safely.

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```
2. **Create a Python Virtual Environment:**
   ```bash
   python -m venv venv
   ```
3. **Activate the Virtual Environment:**
   - **Windows:** `.\venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`
   *(You should see `(venv)` appear at the beginning of your terminal prompt).*
4. **Install Python Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Configure Environment Variables:**
   - In the `backend` folder, create a new file named exactly `.env`.
   - Open `.env` and add your Groq API Key:
     ```env
     GROQ_API_KEY=your_groq_api_key_here
     ```
   *(You can get a free API key from the [Groq Console](https://console.groq.com/)).*
6. **Ensure the Dataset is Present:**
   - Verify that the Kaggle dataset is located at: `backend/data/dataset/instagram analytics_26.csv`.
   - The ML models (`fraud_classifier.pkl`) are already pre-trained and located in the `backend/ml/` folder.
7. **Start the Backend Server:**
   ```bash
   python main.py
   ```
   *The server should now be running at `http://localhost:8000`.*

### Step 3: Frontend Setup (Next.js & React)
The frontend is a modern Next.js application. Leave your backend terminal running and open a **new** terminal window.

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```
2. **Install Node.js Dependencies:**
   Make sure you have Node.js installed (v18 or higher), then run:
   ```bash
   npm install
   ```
3. **Start the Frontend Development Server:**
   ```bash
   npm run dev
   ```

### Step 4: Access the Application
1. Open your web browser and navigate to `http://localhost:3000`.
2. You should see the InstaTrust landing page.
3. To test the system, enter a Post ID from the dataset (e.g., `IG0000001`, `IG0000005`, `IG0000010`) into the search bar and click "Analyze Account".

### Troubleshooting Common Issues
- **`ModuleNotFoundError` in Backend:** Ensure your virtual environment is activated (`.\venv\Scripts\activate`) before running `python main.py`.
- **`Connection Refused` or `FetchError` on Frontend:** Make sure the backend server is running simultaneously on port 8000.
- **LLM Explanation is Missing/Failing:** Double-check that your `GROQ_API_KEY` in the `backend/.env` file is valid and has not expired.
