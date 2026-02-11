import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df=pd.read_csv("Bank Loan.csv")

df = df[['Gender', 'Married', 'ApplicantIncome' , \
         'CoapplicantIncome','LoanAmount', 'Loan_Amount_Term' ,\
         'Credit_History', 'Loan_Status']]
print (df.shape)

#select rows with valid loan amount
#.copy() creates a duplicate of the dataframe or Series
#This method is needed to ensure that changes made to the duplicate
#dataframe do not affect original dataframe

Df1=df[~np.isnan(df['LoanAmount'])].copy()
# print(Df1.shape)

Df1['Total_income']=Df1['ApplicantIncome'] + Df1['CoapplicantIncome']

Df1['Total_Loan_amount'] = Df1['LoanAmount'] * Df1['Loan_Amount_Term']

Df1=Df1.drop(columns=['ApplicantIncome','CoapplicantIncome','LoanAmount','Loan_Amount_Term'])


# print(Df1.loc[Df1['Gender']=='Male'])

Df1.loc[Df1['Gender']=='Male'] = 1
Df1.loc[Df1['Gender']=='Female'] = 2

Df1.loc[Df1['Married']=='Yes'] = 1
Df1.loc[Df1['Married']=='No'] = 2

# print(Df1)

X=Df1
X=X.drop(columns='Loan_Status')

Y=np.array(Df1['Loan_Status'])
Y=Y.astype('i') #convert int32

X_Train,X_Test,Y_Train,Y_Test = train_test_split(X,Y,test_size=0.3, random_state=2025)
lr=LogisticRegression(random_state=2024)
lr.fit(X_Train,Y_Train)


train_score=lr.score(X_Train,Y_Train)
print("Train Score : ",train_score)

test_score=lr.score(X_Test,Y_Test)
print("Test Score : ",test_score)