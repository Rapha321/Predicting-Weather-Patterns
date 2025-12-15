# Predicting Weather Patterns
----------------------------------------------
This project was completed as part of the **Big Data Management Systems and Tools** module in the **Data Science Certificate** program at the University of Waterloo.

#### Project Overview

This study developed machine learning models to predict snowfall and future temperatures using historical weather data and modern big data tools. An Apache Spark environment was used for scalable data processing, while weather data were collected from the Open-Meteo API and explored through comprehensive preprocessing and feature engineering. The project also demonstrated a real-time data streaming architecture using Apache Kafka and Spark.

For snowfall prediction, daily aggregated snowfall data with seasonal features were modeled using Random Forest, Gradient Boosted Trees (GBT), and Decision Tree regressors. Among these, the GBT Regressor achieved the best performance, with the lowest error metrics (RMSE = 0.0092, MAE = 0.0022) and the highest R² value (0.9697), indicating strong capability in capturing nonlinear seasonal patterns.

Temperature prediction focused on forecasting conditions five days (120 hours) ahead. Lagged weather variables and cyclical time features were engineered, and the dataset was split temporally to reflect real-world forecasting scenarios. Linear Regression, Decision Tree, and Random Forest models were evaluated, with the Random Forest Regressor providing the most accurate results (RMSE = 4.688, R² = 0.820).

Additionally, a Kafka–Spark streaming pipeline was implemented to ingest real-time weather data and store it in MongoDB. Despite infrastructure limitations, the pipeline demonstrates scalability and supports future real-time analytics and predictive modeling.

##### Repository Contents

This repository includes the following key files:
1.	[Weather_Forecast_Toronto.ipynb](https://github.com/Rapha321/Predicting-Weather-Patterns/blob/main/WeatherForecastToronto.ipynb) : the prediction models
2.	[Fetch_Data_Kafka.ipynb](https://github.com/Rapha321/Predicting-Weather-Patterns/blob/main/Fetch_Data_Kafka.ipynb) : Apache Kafka for data streaming
3.	[KafkaConsumer_to_Mongodb.py](https://github.com/Rapha321/Predicting-Weather-Patterns/blob/main/KafkaConsumer_to_Mongodb.py) : MongoDB for data storage
4.	[open_meteo_producer.py](https://github.com/Rapha321/Predicting-Weather-Patterns/blob/main/open_meteo_producer.py) : Query for unique weather records to Kafka
5.  [Summary Paper](https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fraw.githubusercontent.com%2FRapha321%2FPredicting-Weather-Patterns%2Frefs%2Fheads%2Fmain%2FGroup9_SummaryPaper.docx&wdOrigin=BROWSELINK)
6.  [Final Report](https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fraw.githubusercontent.com%2FRapha321%2FPredicting-Weather-Patterns%2Frefs%2Fheads%2Fmain%2FFinal%2520Report%2520-%2520Group%25209.docx&wdOrigin=BROWSELINK) 