import pandas as pd

messages = pd.read_csv("EmailCollection.csv",sep='\t',names=["LABEL","MESSAGE"])

import seaborn as sns
import nltk
import matplotlib.pyplot as plt
import re
sns.countplot(x='LABEL',data=messages)
plt.show()
nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
stemmer = nltk.stem.PorterStemmer()
lemmatizer = WordNetLemmatizer()
corpus = []




