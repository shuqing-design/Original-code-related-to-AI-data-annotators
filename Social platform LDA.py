#!/usr/bin/env python
# coding: utf-8

# In[1]:


#!/usr/bin/env python
# coding: utf-8


import os  # Import module
import pandas as pd
import jieba
from collections import Counter

os.chdir(r'F:\主题分析\202507\20250729微博小红书知乎政府文件LDA\20250729社交平台LDA')  # Change to target path (r prefix makes it a raw string, backslashes won't be escaped)
print(os.getcwd())  # Get current working directory path

# Read file with year column
df = pd.read_excel('20250729微博小红书知乎.xlsx')

import pandas as pd

# Check original column names
print(df.columns)

# Rename columns
df.rename(columns={'内容': 'text'}, inplace=True)

# Check modified column names
# print(df.columns)

# Access the new 'text' column
# print(df['text'])


# # 1. Text Cleaning:
# Remove line breaks, spaces, and serial numbers from the original text

import pandas as pd

# 1. Text denoising
# Regex: Remove punctuation and special characters
r1 = r'[\s+\.!\/_,$%^*(+\"\')]+|[:：+——()?【】"”！，。？、~@#￥%%%%%%%%%%%%%%%%……&*（）]+'
# Regex: Keep only Chinese characters, remove English and numbers
r2 = r'[^\u4e00-\u9fa5]'

# Apply regex to clean text
df['text'] = df['text'].str.replace(r1, '', regex=True)  # Remove punctuation
df['text'] = df['text'].str.replace(r2, '', regex=True)  # Remove English and numbers

# 2. Data cleaning
# Remove duplicate texts (based on 'text' column)
df.drop_duplicates(subset='text', keep='first', inplace=True)
# Remove NaN values
df.dropna(subset=['text'], inplace=True)

# 3. Filter short texts (comments with less than 10 characters)
df = df[df['text'].str.len() >= 10]

# 4. Save cleaned data
df.to_csv('cleaned_data_1.csv', encoding='utf-8', index=False)

# Uncomment below line if only need to save 'text' column
# df['text'].to_csv('cleaned_data.csv', encoding='utf-8', index=False)


df.to_excel('cleaned_data_1.xlsx',index=False)


# In[2]:


import pandas as pd
import jieba
from collections import Counter
import jieba
import pandas as pd
import itertools
import collections

# Read data
data = pd.read_csv('cleaned_data_1.csv')  # Import data
data


# # 2. Word Segmentation:
# Use Jieba's jieba.lcut() method for Chinese word segmentation on cleaned text data
# 3. Custom dictionary
# 4. Stop word processing using Harbin Institute of Technology stop word list


# Read stop words
stopwords = set()
with open('./stop_dict/停用词.txt', encoding='utf-8') as f:
    stopwords.update(f.read().splitlines())
with open('./stop_dict/stopwords.txt', encoding='utf-8') as f:
    stopwords.update(f.read().splitlines())
stopwords.update([' ', '', '\n', '\t', '\xa0', '\u3000', '�'])

# Custom dictionary
jieba.load_userdict('./stop_dict/自定义词.txt')

# Define synonym dictionary
replace_dict = {}
with open('stop_dict/同义词.txt', 'r', encoding='utf-8') as file: # teacher/educator  
    for line in file:
        parts = line.strip().split()
        if len(parts) == 2:
            key, value = parts
            replace_dict[key] = value
        else:
            print(f"Ignoring improperly formatted line: {line}")

# Word segmentation preprocessing function
def get_cut_content(x):
    x = x.lower()
    words = jieba.cut(x, cut_all=False, HMM=True)
    final = [replace_dict.get(word, word) for word in words if word not in stopwords and not word.isdigit()]
    return final

# Process text
text = data['text'].astype(str).map(get_cut_content)
text = text.apply(lambda x: [word for word in x if len(word) > 1])

# Save preprocessing results
result_df = pd.DataFrame({'text_cut': text.map(lambda x: ' '.join(x))})
result_df.to_excel('segmentation_results_2.xlsx', index=False)
result_df.to_csv('segmentation_results_2.csv', index=False)

# Save segmented results as txt file
with open('segmented_text_2.txt', 'w', encoding='utf-8') as file:
    for line in text:
        file.write(' '.join(line) + '\n')

# Add segmentation results as new column
data['text_cut'] = result_df['text_cut']

# Save data with segmentation results
data.to_excel('segmentation_results_with_cut.xlsx', index=False)  # Save as Excel with segmentation results
#data.to_csv('segmentation_results_with_cut.csv', index=False, encoding='utf-8')  # Save as CSV with segmentation results


# Calculate word frequency and frequency ratio
all_words = list(itertools.chain(*text))
word_counts = collections.Counter(all_words)
total_word_count = sum(word_counts.values())

word_counts_top_with_ratio = []
for word, count in word_counts.items():
    frequency_ratio = count / total_word_count
    word_counts_top_with_ratio.append((word, count, frequency_ratio))

word_counts_top_with_ratio.sort(key=lambda x: x[1], reverse=True)
word_counts_top_with_ratio = word_counts_top_with_ratio[:20]

word_counts_df = pd.DataFrame(word_counts_top_with_ratio, columns=['word', 'count', 'frequency_ratio'])
word_counts_df.to_excel('top20_word_frequency.xlsx', index=False)
word_counts_df.to_csv('top20_word_frequency.csv', index=False)



# Get word frequency statistics for all words
word_counts_all = word_counts.most_common(len(word_counts))
pd.DataFrame(word_counts_all, columns=['word', 'count']).to_excel('all_word_frequencies.xlsx', index=0)  # Save word frequency results
pd.DataFrame(word_counts_all, columns=['word', 'count']).to_csv('all_word_frequencies.csv', index=0)  # Save word frequency results


# Text processing
datas=pd.read_csv(f'top20_word_frequency.csv',)
list1=list(datas['word'])
list2=list(datas['count'])
list3=[]
datas.head(21)


# | No. | Word                    | Count | Frequency\_Ratio | No. | Word         | Count | Frequency\_Ratio |
# | --: | :---------------------- | :---- | :--------------- | --: | :----------- | :---- | :--------------- |
# |   1 | data                    | 1 785 | 0.040078         |  11 | driving      | 156   | 0.003503         |
# |   2 | annotation              | 1 535 | 0.034465         |  12 | capability   | 146   | 0.003278         |
# |   3 | work / job              | 416   | 0.009340         |  13 | project      | 142   | 0.003188         |
# |   4 | model                   | 337   | 0.007567         |  14 | intelligence | 141   | 0.003166         |
# |   5 | artificial intelligence | 268   | 0.006017         |  15 | automatic    | 140   | 0.003143         |
# |   6 | company                 | 266   | 0.005972         |  16 | technology   | 135   | 0.003031         |
# |   7 | training                | 253   | 0.005681         |  17 | Weibo        | 133   | 0.002986         |
# |   8 | video                   | 200   | 0.004491         |  18 | team         | 128   | 0.002874         |
# |   9 | development             | 170   | 0.003817         |  19 | platform     | 121   | 0.002717         |
# |  10 | learning                | 168   | 0.003772         |  20 | service      | 118   | 0.002649         |
# 

# In[3]:


# # LDA Topic Modeling

# This code uses pandas' read_excel function to read a dataset named "segmentation_results_2.xlsx" from an Excel file. The data is stored in a DataFrame called data. Then it performs word segmentation on the 'text_cut' column of the DataFrame, splitting each text into words. The segmented results are stored in a list called text_cut. Finally, it prints the first five segmented text examples to verify the segmentation process.


import pandas as pd

# Read dataset
data = pd.read_excel('segmentation_results_with_cut.xlsx')

# Remove empty rows
data.dropna(subset=['text_cut'], inplace=True)  # Delete rows where text_cut is empty

# Perform word segmentation (assuming text_cut column already contains segmented results)
text_cut = data['text_cut'].tolist()

# Save data after removing empty rows as new file
output_file_path = 'segmentation_results_with_cut_no_empty_rows.xlsx'
data.to_excel(output_file_path, index=False)
print(f'Data after removing empty rows saved as: {output_file_path}')



import pandas as pd

# Read dataset
data = pd.read_excel('segmentation_results_with_cut.xlsx')

# Perform word segmentation
text_cut = []
for text in data['text_cut']:
    if isinstance(text, str):  # Check if value is string type
        text_cut.append(text.split())
    else:
        text_cut.append([])  # If not string type, add empty list or handle differently

# Print segmentation examples
# print(text_cut[:5])  # Print first 5 segmented texts


# This code performs topic modeling using LDA (Latent Dirichlet Allocation). First, we need to preprocess and represent the text. We use the Dictionary function from gensim to create a dictionary that converts text into bag-of-words representation. Then we convert the text into bag-of-words corpus. Next, we use the TF-IDF model to represent the text and calculate TF-IDF values.


from gensim.corpora import Dictionary
from gensim.models import TfidfModel
from gensim.models import LdaModel
from gensim.models import CoherenceModel
import pandas as pd
import matplotlib.pyplot as plt

dictionary = Dictionary(text_cut) # Create dictionary
dictionary.filter_extremes(no_below=5, no_above=0.5) # Remove words appearing only once or in over 1% of documents
corpus = [dictionary.doc2bow(text) for text in text_cut] # Convert text to bag-of-words representation

# Calculate TF-IDF
tfidf_model = TfidfModel(corpus, id2word=dictionary)
corpus_tfidf = tfidf_model[corpus]
# Output dictionary and document count
print('Number of unique tokens: %d' % len(dictionary))
print('Number of documents: %d' % len(corpus))


# In[8]:


from tqdm import tqdm
from gensim.corpora import Dictionary
from gensim.models import TfidfModel
from gensim.models import LdaModel
from gensim.models import CoherenceModel
import pandas as pd
import matplotlib.pyplot as plt

# Calculate perplexity
def calculate_perplexity(min_topics, max_topics, corpus_tfidf, dictionary):
    perplexities = []
    for i in range(min_topics, max_topics + 1):
        print(i, end=' ')
        lda_model = LdaModel(corpus=corpus_tfidf, id2word=dictionary, alpha='auto', eta='auto', 
                             iterations=100,passes=3, num_topics=i, random_state=4)
        perplexity = lda_model.log_perplexity(corpus_tfidf)
        perplexities.append(perplexity)
    return perplexities

# Calculate coherence
def calculate_coherence(min_topics, max_topics, corpus_tfidf, dictionary, texts):
    coherences = []
    for i in range(min_topics, max_topics + 1):
        print(i, end=' ')
        lda_model = LdaModel(corpus=corpus_tfidf, id2word=dictionary, alpha='auto', eta='auto', 
                             iterations=100,passes=3, num_topics=i, random_state=4)
        coherence_model = CoherenceModel(model=lda_model, texts=texts, dictionary=dictionary, coherence='c_v')
        coherence = coherence_model.get_coherence()
        coherences.append(coherence)
    return coherences

# Main program
min_topics = 1
max_topics = 11
perplexities = calculate_perplexity(min_topics, max_topics, corpus_tfidf, dictionary)

# Pass text dataset as parameter to calculate_coherence
coherences = []
for i in tqdm(range(min_topics, max_topics + 1), desc='Calculating coherence'):
    coherence = calculate_coherence(i, i, corpus_tfidf, dictionary, text_cut)
    coherences.append(coherence)

# Output perplexity and coherence
print("Perplexity:", perplexities)
print("Coherence:", coherences)



# In[10]:


import matplotlib.pyplot as plt
# Add this line to specify default font and solve Chinese display garbled characters
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  # Set default font to SimHei or Songti
plt.rcParams['axes.unicode_minus'] = False  # Solve the problem of minus sign showing as box
# Generate x-axis data
x_values = list(range(min_topics, max_topics + 1))

# Plot perplexity line chart
plt.figure(figsize=(10, 5))
plt.plot(x_values, perplexities, marker='o')
plt.title('Perplexity Line Chart by Number of Topics')
plt.xlabel('Number of Topics')
plt.ylabel('Perplexity')
plt.savefig('perplexity.png')  # Save perplexity line chart
plt.show()

# Plot coherence line chart
plt.figure(figsize=(10, 5))
plt.plot(x_values, coherences, marker='o')
plt.title('Coherence Line Chart by Number of Topics')
plt.xlabel('Number of Topics')
plt.ylabel('Coherence')

plt.savefig('coherence.png')  # Save coherence line chart
plt.show()


# This code calculates perplexity and coherence for LDA topic models. It defines two functions to calculate perplexity and coherence respectively. Then in the main program it calls these functions and outputs the results.

# Perplexity and coherence are used to evaluate topic model performance. Perplexity measures how well the model predicts new documents - lower values indicate better performance. Coherence measures the semantic consistency between topics - higher values indicate stronger topic coherence.

# Based on the perplexity and coherence data, when the number of topics is 9, the perplexity is relatively low compared to other numbers, and the coherence is relatively high. This indicates that with 9 topics, the model performs better at predicting new documents and has stronger topic coherence. Therefore, choosing 9 topics is reasonable based on the provided metrics.

# This code plots line charts showing how perplexity and coherence change with the number of topics. First, it specifies a default font to solve Chinese display issues. Then it generates x-axis data representing the range of topic numbers. Next, it plots separate line charts for perplexity and coherence, saves them as images.


# In[22]:


import pprint
#=== Optimal topic number modeling
num_topics=8 # Number of topics
lda = LdaModel(
                corpus=corpus_tfidf,
                id2word=dictionary,
                alpha='auto',
                eta='auto',
                iterations=100,
                passes=2,
                num_topics=num_topics,
                random_state=10
                )

# Display topics
pprint.pprint(lda.show_topics(num_topics=num_topics,num_words=30))
import pyLDAvis.gensim_models
import pyLDAvis
pyLDAvis.enable_notebook()

# lda, corpus is document-term matrix, dictionary is vocabulary
vis = pyLDAvis.gensim_models.prepare(lda, corpus, dictionary,sort_topics=False)
# pyLDAvis.display(vis)


# pyLDAvis provides an intuitive visualization to help interpret LDA (Latent Dirichlet Allocation) topic modeling results. When using pyLDAvis to visualize LDA topics, there are several main components:


# In[23]:


import itertools
import collections
import pandas as pd
import numpy as np
#=== Save topic-word distribution
topic = []
for i in range(num_topics):
    topic.append(np.array(lda.show_topic(i,topn=100))[:,0])
    topic.append(np.array(lda.show_topic(i,topn=100))[:,1])
topic = pd.DataFrame(topic).T
topic.columns = list(itertools.chain(*[['topic{}_word'.format(i),'topic{}_distribution'.format(i)] for i in range(num_topics)]))
topic.to_excel('lda_topic_word_distribution.xlsx')
#=== Save document-topic distribution
data_lda = lda.get_document_topics(corpus,minimum_probability=0)
data_lda = pd.DataFrame([dict(data_lda[i]) for i in range(data.shape[0])])
data_lda.columns=['topic{}'.format(i) for i in range(num_topics)]
for i in range(num_topics):
    data['topic{}'.format(i)] = data_lda['topic{}'.format(i)].values
data['max_topic'] = np.argmax(data[['topic{}'.format(i) for i in range(num_topics)]].values,axis=1)
data.to_excel('data_with_lda_results.xlsx',index=0)
import pyLDAvis.gensim_models # Save results as html file
d=pyLDAvis.gensim_models.prepare(lda, corpus, dictionary,sort_topics=False)
pyLDAvis.save_html(d, 'lda_visualization.html')  # Save results as html file


# In[24]:


import pandas as pd

# 1. Read the Excel file
df = pd.read_excel('data_with_lda_results.xlsx')

# 2. Calculate statistics for max_topic column
topic_stats = df['max_topic'].value_counts().sort_index()
topic_percentage = (df['max_topic'].value_counts(normalize=True).sort_index() * 100).round(2)

# 3. Create a summary DataFrame
summary_df = pd.DataFrame({
    'Topic': topic_stats.index,
    'Count': topic_stats.values,
    'Percentage (%)': topic_percentage.values
})

# 4. Print the results
print("Topic Distribution Statistics:")
print(summary_df.to_string(index=False))

# 5. Save the results to a new Excel file
summary_df.to_excel('topic_distribution_stats.xlsx', index=False)
print("\nResults saved to 'topic_distribution_stats.xlsx'")



# | No. | Topic Name (EN) | Keywords (EN) | Rationale | Share (%) |
# |---:|:---|:---|:---|---:|
# | 0 | Part-time & Gig Work for Model Training | part-time, model, training, AI, webpage | High-weight “part-time” signals the dominant gig pattern; “model training” is the core task of annotators. | 11.48 |
# | 1 | Civil-service Exam & Job-seeking Resources | civil-service exam, study, learning, company, open-source | Many job seekers treat data annotation as a stepping-stone; “exam” & “study” reveal the need for test prep and self-learning. | 11.62 |
# | 2 | Career Transition & Job Development | job, career-change, company, position, development | “Career-change” and “position” highlight annotation roles as a springboard into AI, illustrating mobility ambitions. | 10.47 |
# | 3 | Autonomous Driving & Robotics Data | model, video, robot, Tesla, Baidu | Heavy presence of “Tesla” & “driving” points to 2D/3D annotation for autonomous vehicles—a major client segment. | 21.81 |
# | 4 | Short-video & Weibo Content Annotation | video, Weibo, picture, food-delivery, USD | “Video” & “Weibo” indicate social-media content moderation/annotation tasks tied to platform gig work. | 12.34 |
# | 5 | AI Product Annotation & Sample Management | AI, content, product, sample, path | “Sample” & “marking” directly map to daily operations—labeling, QA, and dataset management. | 9.04 |
# | 6 | Internship & Corporate Recruitment | company, internship, job, future, résumé | “Internship” & “recruitment” show annotation jobs are often offered as internships or campus partnerships. | 13.77 |
# | 7 | Open-source Tools & Training Ecosystem | open-source, tools, machine, learning, platform | “Open-source” & “tools” underscore annotators’ need to master labeling/QA software and continuous upskilling. | 9.47 |

# 
# ---
# 
# ### ✅ Phase 1: Environment Setup & Data Loading
# - **Set working directory**: `os.chdir()` to the folder containing the data.
# - **Read original policy documents**: `pandas.read_excel('policy_documents.xlsx')`, which contains a column named “内容” (main content).
# 
# ---
# 
# ### ✅ Phase 2: Text Cleaning
# - **Regex-based denoising**:
#   - Remove punctuation, special symbols, English letters and numbers.
#   - Keep only Chinese characters.
# - **Data cleaning**:
#   - Deduplicate (`drop_duplicates`), drop empty rows (`dropna`).
#   - Filter out short texts (fewer than 10 characters).
# - **Outputs**:
#   - `cleaned_data_1.csv/.xlsx`.
# 
# ---
# 
# ### ✅ Phase 3: Chinese Tokenization & Stop-word Removal
# - **Tools**: `jieba` + custom dictionary + Harbin Institute of Technology stop-word list.
# - **Synonym normalization**: unify near-synonyms via `同义词.txt`.
# - **Outputs**:
#   - Tokenized results: `segmentation_results_2.csv/.xlsx`.
#   - Plain tokenized corpus: `segmented_text_2.txt` (one document per line).
#   - Word-frequency tables: `top20_word_frequency.xlsx` and `all_word_frequencies.xlsx`.
# 
# ---
# 
# ### ✅ Phase 4: LDA Topic-Modeling Preparation
# - **Build dictionary**: `gensim.corpora.Dictionary(text_cut)`.
# - **Filter extremes**: `filter_extremes(no_below=5, no_above=0.5)`.
# - **Vectorize texts**:
#   - Bag-of-Words (`doc2bow`).
#   - TF-IDF weighting (`TfidfModel`).
# - **Outputs**:
#   - Dictionary size and document count.
# 
# ---
# 
# ### ✅ Phase 5: Model Training & Evaluation (LDA)
# - **Topic-number selection**: train LDA models from 1 to 11 topics.
# - **Evaluation metrics**:
#   - **Perplexity**: lower is better.
#   - **Coherence**: higher is better.
# - **Visual evaluation**:
#   - Plot Perplexity & Coherence curves.
# - **Final model**: choose `num_topics=7` (based on manual inspection of the plots).
# - **Topic display**: `lda.show_topics(num_topics=7, num_words=30)`.
# 
# ---
# 
# ### ✅ Phase 6: Results Export & Visualization
# - **Visualization**:
#   - Interactive topic visualization via `pyLDAvis`: `lda_visualization.html`.
# - **Data exports**:
#   - **Topic-word distributions**: `lda_topic_word_distribution.xlsx` (top 100 words per topic with probabilities).
#   - **Document-topic distributions**: `data_with_lda_results.xlsx` (each document’s probability for every topic).
#   - **Topic distribution summary**: `topic_distribution_stats.xlsx` (document counts and percentages per topic).
# 
# ---
# 

# In[ ]:




