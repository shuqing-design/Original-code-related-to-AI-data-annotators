#!/usr/bin/env python
# coding: utf-8

# In[11]:


#!/usr/bin/env python
# coding: utf-8


import os  # Import module
import pandas as pd
import jieba
from collections import Counter

os.chdir(r'F:\主题分析\202507\20250729微博小红书知乎政府文件LDA\20250729政策文件LDA改')  # Change to target path (r prefix makes it a raw string, backslashes won't be escaped)
print(os.getcwd())  # Get current working directory path

# Read file with year column
df = pd.read_excel('政策文件.xlsx')

import pandas as pd

# Check original column names
print(df.columns)

# Rename columns
df.rename(columns={'正文': 'text'}, inplace=True)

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


# In[9]:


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
# |   1 | data                    | 2123  | 0.066012         |  11 | high-quality | 184   | 0.005721         |
# |   2 | annotation              | 1567  | 0.048724         |  12 | digital      | 177   | 0.005504         |
# |   3 | industry                | 594   | 0.018470         |  13 | national     | 173   | 0.005379         |
# |   4 | development             | 500   | 0.015547         |  14 | talent       | 160   | 0.004975         |
# |   5 | artificial intelligence | 402   | 0.012500         |  15 | promote      | 151   | 0.004695         |
# |   6 | base                    | 300   | 0.009328         |  16 | field        | 143   | 0.004446         |
# |   7 | enterprise              | 286   | 0.008893         |  17 | employment   | 140   | 0.004353         |
# |   8 | sector                  | 201   | 0.006250         |  18 | economy      | 136   | 0.004229         |
# |   9 | construction            | 197   | 0.006125         |  19 | Baidu        | 123   | 0.003825         |
# |  10 | technology              | 186   | 0.005783         |  20 | —            | —     | —                |
# 

# In[10]:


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


# In[4]:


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
                             iterations=100,passes=2, num_topics=i, random_state=4)
        perplexity = lda_model.log_perplexity(corpus_tfidf)
        perplexities.append(perplexity)
    return perplexities

# Calculate coherence
def calculate_coherence(min_topics, max_topics, corpus_tfidf, dictionary, texts):
    coherences = []
    for i in range(min_topics, max_topics + 1):
        print(i, end=' ')
        lda_model = LdaModel(corpus=corpus_tfidf, id2word=dictionary, alpha='auto', eta='auto', 
                             iterations=100,passes=2, num_topics=i, random_state=4)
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



# In[5]:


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


# In[6]:


import pprint
#=== Optimal topic number modeling
num_topics=7 # Number of topics
lda = LdaModel(
                corpus=corpus_tfidf,
                id2word=dictionary,
                alpha='auto',
                eta='auto',
                iterations=100,
                passes=2,
                num_topics=num_topics,
                random_state=3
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


# In[7]:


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


# In[8]:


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



# Here is the English translation of the table:
# 
# | No. | Topic Name                                | Keywords                                                                                                                  | Rationale                                                                                                                                                                                                                    | Share (%) |
# |-----|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
# | 1   | Government Public-Data Governance         | Chinese government, service platform, public data, government affairs, license, data processing, ecosystem               | Macro-level focus on the government’s role in data openness and governance, providing compliance frameworks and data sources for data annotators.                                                                            | 1.69      |
# | 2   | Regional Autonomous-Driving Pilots        | Changsha, Jiangxi, Shanxi, driving, vehicle, map, autonomous, training, raw data                                          | Local pilot projects generate large volumes of 2D/3D annotation demand for autonomous-driving tasks, directly matching the core work scenarios of data annotators.                                                             | 6.78      |
# | 3   | Baidu Base-Style Industrial Expansion     | Baidu, recruitment, billion-yuan, Hunan, Sichuan, Guizhou, driving, industrial base, training                             | Leading firms such as Baidu build bases in multiple provinces and hire annotators in bulk, illustrating the “company + base + training” model.                                                                               | 25.42     |
# | 4   | Industry-Park Government-Enterprise Coop. | Guizhou, industrial park, national-level, industry-education integration, research institute, technical support, company  | Industrial parks are concentrated employment hubs for data annotators; keywords highlight the clustering effect of “government-enterprise co-construction and industry-education integration.”                              | 28.81     |
# | 5   | Occupational System & Policy Roll-Out     | guideline, system, standard, occupation, employment, implementation, practical training, data security                    | At the national level, data annotators are formally classified, with standards and training systems determining job norms and curricula.                                                                                     | 33.90     |
# | 6   | Provincial Pilot-First Programs           | Datong (Shanxi), agreement, provincial, pilot-first, shortlist, entry, training, skills                                   | Local governments introduce annotation projects through “pilot-first” shortlists, coupled with training and skill certification to create regional talent pools.                                                               | 1.69      |
# | 7   | Shenyang Benchmark & Expert Guidance      | Shenyang city, group, committee, expert, benchmark, designation, research institution, 10,000-person team                | Shenyang builds a showcase of “experts + benchmark + 10,000-person team,” highlighting demand for high-end annotation and quality-control roles.                                                                             | 1.69      |

# 
# ---
# 
# ### ✅ Phase 1: Environment Setup & Data Loading
# - **Set working directory**: `os.chdir()` to the folder containing the data.
# - **Read original policy documents**: `pandas.read_excel('policy_documents.xlsx')`, which contains a column named “正文” (main content).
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




