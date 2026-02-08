# 🏦 Home Loan Approval Predictor

A machine learning web application that predicts home loan approval status based on applicant details. Built with Streamlit and Logistic Regression.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Latest-orange.svg)

## 📋 Overview

This project uses a Logistic Regression model to predict whether a home loan application will be approved based on various applicant features such as income, credit history, loan amount, and demographic information.

## ✨ Features

- **Interactive Web Interface**: User-friendly Streamlit interface for easy data input
- **Real-time Predictions**: Instant loan approval predictions with probability scores
- **Comprehensive Input Fields**: Supports multiple applicant parameters including:
  - Personal details (Gender, Marital Status, Dependents, Education)
  - Employment status
  - Income details (Applicant and Co-applicant)
  - Loan information (Amount, Term, Credit History)
  - Property location

## 🚀 Demo

The application provides:
- ✅ Loan approval status (Approved/Not Approved)
- 📊 Approval probability percentage
- 🎨 Clean and intuitive user interface

## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **scikit-learn** - Machine learning model
- **Joblib** - Model serialization

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/Namanbansal9414/home-loan-approval-predictor.git
cd home-loan-approval-predictor
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required dependencies:
```bash
pip install streamlit pandas numpy scikit-learn joblib
```

## 🎯 Usage

1. Ensure all model files are in the project directory:
   - `Logreg_Home_Loan_Approval.pkl`
   - `scaler.pkl`
   - `columns.pkl`

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. Open your browser and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

4. Fill in the applicant details and click "🔍 Predict Loan Approval"

## 📊 Model Details

- **Algorithm**: Logistic Regression
- **Features**: Demographic, financial, and property-related attributes
- **Preprocessing**: Standard scaling applied to numerical features
- **Output**: Binary classification (Approved/Not Approved) with probability score

## 📁 Project Structure

```
home-loan-approval-predictor/
│
├── app.py                              # Main Streamlit application
├── Home_Loan_Approval.ipynb            # Jupyter notebook for model training
├── loan_sanction_train.csv             # Training dataset
├── Logreg_Home_Loan_Approval.pkl       # Trained logistic regression model
├── scaler.pkl                          # Fitted StandardScaler
├── columns.pkl                         # Feature column names
└── README.md                           # Project documentation
```

## 🔧 Input Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| Gender | Categorical | Male/Female |
| Married | Categorical | Yes/No |
| Dependents | Categorical | 0/1/2/3 |
| Education | Categorical | Graduate/Not Graduate |
| Self Employed | Categorical | Yes/No |
| Applicant Income | Numeric | Monthly income of applicant |
| Coapplicant Income | Numeric | Monthly income of co-applicant |
| Loan Amount | Numeric | Loan amount in thousands |
| Loan Amount Term | Numeric | Term of loan in months |
| Credit History | Binary | 1 (Good) / 0 (Bad) |
| Property Area | Categorical | Urban/Semiurban/Rural |

## 📈 Model Training

The model was trained using the dataset in `loan_sanction_train.csv`. For detailed training steps and exploratory data analysis, refer to the `Home_Loan_Approval.ipynb` notebook.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

Your Name
- GitHub: [@NamanBansal9414](https://github.com/Namanbansal9414?tab=repositories)
- LinkedIn: [@NamanBansal9509](https://www.linkedin.com/in/namanbansal9509/)


## 📧 Contact

For questions or feedback, please open an issue on GitHub and direct DM on LinkedIn.


---