👥 Customer Segmentation using K-Means

A machine learning project that uses K-Means Clustering to segment customers based on their Annual Income and Spending Score.

The project also includes an interactive Streamlit web interface for exploring customer segments and predicting the cluster of a new customer.

---

🚀 Features

- 📊 Customer dataset analysis
- 🔄 Data standardization using "StandardScaler"
- 📉 Elbow Method for cluster analysis
- 🤖 K-Means Clustering
- 🎯 Customer cluster prediction
- 📍 Cluster centroid visualization
- 📈 Customer segmentation scatter plot
- 🌐 Interactive Streamlit interface
- 📋 Clustered dataset display
- ⬇️ Download clustered dataset

---

🧠 Machine Learning

Algorithm

K-Means Clustering

K-Means is an unsupervised machine learning algorithm that groups similar data points into clusters.

The model uses two features:

Annual Income (k$)
Spending Score (1-100)

The project uses:

K = 5

---

📊 Dataset

The project uses the Mall Customers dataset.

The complete dataset contains customer information such as:

- Customer ID
- Gender
- Age
- Annual Income
- Spending Score

For clustering, the model uses:

Feature| Description
Annual Income (k$)| Customer's annual income
Spending Score (1-100)| Customer spending behavior score

---

🔬 Methodology

The project follows these steps:

Dataset
   ↓
Feature Selection
   ↓
StandardScaler
   ↓
Elbow Method
   ↓
K-Means Clustering
   ↓
Cluster Assignment
   ↓
Centroid Calculation
   ↓
Visualization
   ↓
New Customer Prediction

---

📈 Elbow Method

The Elbow Method is used to analyze different values of K by calculating the Within-Cluster Sum of Squares (WCSS).

The project evaluates:

K = 1 to 10

The final model uses:

K = 5

---

🌐 Streamlit Web Application

The project includes a user-friendly web interface built with Streamlit.

Dashboard

The dashboard provides an overview of the customer dataset and clustering model.

Customer Prediction

Users can enter:

Annual Income
Spending Score

and click:

Analyze Customer

The model then predicts the customer's cluster.

Visualization

The application displays:

- Customer distribution
- Cluster groups
- Cluster centroids
- Elbow Method graph

Cluster Summary

The application also provides information about:

- Number of customers in each cluster
- Average income
- Average spending score

---

🛠️ Technologies

Python
Pandas
Scikit-learn
Matplotlib
Streamlit

---

📁 Project Structure

customer-segmentation-kmeans/
│
├── app.py
├── customer_segmentation.py
├── mall_customers.csv
├── requirements.txt
└── README.md

File| Description
"app.py"| Streamlit web application
"customer_segmentation.py"| Original K-Means implementation
"mall_customers.csv"| Customer dataset
"requirements.txt"| Required Python libraries
"README.md"| Project documentation

---

⚙️ Installation

Clone the repository:

git clone https://github.com/YOUR-USERNAME/customer-segmentation-kmeans.git

Open the project:

cd customer-segmentation-kmeans

Install the required libraries:

pip install -r requirements.txt

---

▶️ Run the Machine Learning Code

python customer_segmentation.py

---

🌐 Run the Web Interface

streamlit run app.py

The Streamlit application will open in your browser.

---

📌 Example

Input:

Annual Income: 70 k$
Spending Score: 80

Output:

Predicted Cluster: Cluster X

The predicted cluster depends on the trained K-Means model.

---

🎯 Learning Outcomes

Through this project, I learned:

- Unsupervised Machine Learning
- K-Means Clustering
- Feature Scaling
- StandardScaler
- Elbow Method
- WCSS
- Cluster Centroids
- Data Visualization
- Streamlit Web Application Development

---

🔮 Future Enhancements

- Add more customer features
- Compare K-Means with other clustering algorithms
- Add interactive charts
- Add detailed cluster profiling
- Deploy the Streamlit application online

---

👩‍💻 Author

Faizah Tisekar

Computer Engineering Student

---

⭐ If you find this project useful, feel free to explore the repository and give it a star!