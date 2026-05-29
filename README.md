# 🎓 Student Performance Predictor

An intuitive, end-to-end Machine Learning and API workflow that predicts a student's final exam score based on their study habits, stress levels, and academic history.

---

## 🌟 Project Overview
This project uses **Artificial Intelligence (Machine Learning)** to analyze student habits and predict their final exam score. 

Imagine you want to know how a student will perform on their final exam. Instead of guessing, we look at historical data from thousands of students, find patterns (like how study hours or stress affect scores), and build a predictive calculator. 

We then wrap this calculator in a **Web API (Web Service)** so that other applications (like a school portal or mobile app) can send a student's profile and instantly receive a predicted score.

---

## 📂 Project Structure
Here is how the project files are organized:

```text
The First Step/
├── Data/
│   └── student_performance_dataset.csv  <- The raw data (historical student records)
├── Main.ipynb                           <- The "laboratory" (where the AI is built & trained)
├── main.py                              <- The "service booth" (the web server that serves the AI)
├── model.pkl                            <- The AI's "brain" (saved trained model)
└── .venv/                               <- Virtual environment containing python dependencies
```

---

## 🔄 Step-by-Step Workflow (For Laymen)

Here is exactly how the project goes from raw numbers to a live AI prediction service:

### 📥 Step 1: Gathering the Raw Material (`Data/`)
Everything starts with history. We have a database of 3,000 students in `student_performance_dataset.csv`. For each student, we recorded many columns (like age, sleep habits, career goals, etc.).
To predict the **final exam score**, we choose the most relevant features (clues):
*   **Study Hours per Day** (How much they study)
*   **Deep Work Sessions** (How many focused study sessions they do)
*   **Assignment Completion Rate** (Percentage of homework submitted)
*   **Attendance Percentage** (How often they show up to class)
*   **Social Media Hours** (Daily distraction time)
*   **Financial Stress** (Scale of 1-10)
*   **Career Goal** (What they want to become)

---

### 🧪 Step 2: Training the AI (`Main.ipynb`)
Think of `Main.ipynb` as a school where we teach our AI model. Here are the steps the programmer took inside this digital notebook:

1.  **Loading the Data:** The computer reads the CSV file using a tool called `pandas`.
2.  **Handling Missing Information (Cleaning):** Some students didn't report their social media hours. To fix this gap, we calculated the average social media hours of everyone else and filled in the blanks.
3.  **Translating Words to Numbers (Encoding):** Computers can't do math on words like "Engineering" or "Medical". We use a translator called `LabelEncoder` to convert career goals into numbers:
    *   `0` ➔ **Arts**
    *   `1` ➔ **Business**
    *   `2` ➔ **Engineering**
    *   `3` ➔ **Medical**
    *   `4` ➔ **Research**
4.  **Splitting for a Fair Test:** We split our 3,000 student records into two piles:
    *   **Training Set (80% / 2,400 students):** The study material. The AI uses this to learn patterns (e.g., *"higher attendance usually means higher scores"*).
    *   **Testing Set (20% / 600 students):** The exam. We hide this from the AI until the end to see if it can accurately guess scores for students it has never seen before.
5.  **Learning (Linear Regression):** We train a model called **Linear Regression**. It acts like drawing a line of best fit through data points to figure out how much weight to give each clue.
6.  **Saving the Brain (`model.pkl`):** Once trained, we package the AI's math equations and save them to a file named `model.pkl` (using `joblib`). This is the portable, trained "brain" ready to be used.

---

### 🌐 Step 3: Serving the AI to the World (`main.py`)
Now that we have a saved AI brain, we need a way for others to use it. That's what `main.py` does. It uses a framework called **FastAPI** to run a local web server.

Imagine a restaurant:
*   **The Client (User):** You, ordering a prediction.
*   **The Waiter (`main.py`):** Takes your order, makes sure you gave it all the right details, brings it to the chef, and returns your food.
*   **The Chef (`model.pkl`):** Reads the details, does the math, and outputs the final score.

Here is the code workflow:
1.  **Load the Brain:** The server loads `model.pkl` when starting up.
2.  **Verify the Order (Pydantic Schema):** The code defines a `StudentData` template. If someone sends an request with missing or incorrect information (e.g., writing letters instead of a number for attendance), the server will politely reject it.
3.  **Run the Predictor (`/predict` endpoint):** When a valid request arrives, the server passes the numbers into the loaded model, receives the predicted score, and sends it back as JSON.

---

## 🚀 How to Run the Project

Follow these steps to run the predictor on your own computer:

### 1. Set Up Your Environment
Open your terminal and ensure you are in the project folder:
```bash
# Activate the existing virtual environment
source .venv/bin/activate
```

### 2. Install Required Packages
If not already installed, install the essential libraries:
```bash
pip install fastapi uvicorn joblib scikit-learn pandas pydantic
```

### 3. Run the Web Server
Launch the server using `uvicorn`:
```bash
uvicorn main:app --reload
```
*You should see output indicating that the server is running on `http://127.0.0.1:8000`.*

---

## 🧪 Testing the API

Once the server is running, you can test it by sending a student's profile.

### Example Request
Open a new terminal tab and run this command:

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{
       "study_hours_per_day": 5.5,
       "deep_work_sessions": 4.0,
       "assignment_completion_rate": 85.0,
       "attendance_percentage": 90.0,
       "social_media_hours": 2.0,
       "financial_stress": 3,
       "career_goal": 2
     }'
```
*(Note: `"career_goal": 2` corresponds to **Engineering**)*

### Expected Response
The server will respond with the predicted final exam score:
```json
{
  "final_exam_score": 62.45
}
```

---

## 📊 Summary of Career Goal Mappings
When sending a request to the API, use the corresponding numbers for the `career_goal` parameter:

| Career Goal | Code Number |
| :--- | :--- |
| **Arts** | `0` |
| **Business** | `1` |
| **Engineering** | `2` |
| **Medical** | `3` |
| **Research** | `4` |
