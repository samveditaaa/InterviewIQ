QUESTIONS = {
    'Software Developer': [
        {'id':'sde_1','question':'What is the difference between a process and a thread?',
         'reference':'A process has its own address space and resources. Threads within a process share memory and resources, but each thread has its own execution stack. Threads have lower creation and context-switch overhead, but shared memory requires synchronization to avoid race conditions.',
         'concepts':['address space','share memory','stack','synchronization','race conditions']},
        {'id':'sde_2','question':'Explain the time complexity of binary search and its precondition.',
         'reference':'Binary search requires sorted data. It compares the target with the middle element and eliminates half the search interval at each step. Its time complexity is O(log n) and iterative implementations use O(1) auxiliary space.',
         'concepts':['sorted','middle','half','O(log n)','O(1)']},
        {'id':'sde_3','question':'What are REST API methods GET, POST, PUT and DELETE typically used for?',
         'reference':'RESTful APIs commonly use GET to retrieve resources, POST to create resources, PUT to replace a resource, and DELETE to remove a resource. HTTP status codes communicate outcomes and clients and servers exchange representations such as JSON.',
         'concepts':['GET','POST','PUT','DELETE','status codes','JSON']},
    ],
    'Data Analyst': [
        {'id':'da_1','question':'How do you handle missing values in a dataset?',
         'reference':'First inspect the missingness pattern and why values are absent. Depending on the feature and dataset, drop rows or columns, impute numerical features with median or mean, impute categorical features with mode, or use a missing indicator. Fit imputation using training data only to prevent data leakage.',
         'concepts':['missingness','median','mean','mode','data leakage']},
        {'id':'da_2','question':'What is the difference between INNER JOIN and LEFT JOIN in SQL?',
         'reference':'INNER JOIN returns only matching rows between the two tables under the join condition. LEFT JOIN returns all rows from the left table and matching right-table rows, filling unmatched right-side columns with NULL.',
         'concepts':['matching','left table','NULL','join condition']},
    ],
    'ML Engineer': [
        {'id':'ml_1','question':'What is overfitting and how can you reduce it?',
         'reference':'Overfitting occurs when a model learns training noise and generalizes poorly to unseen data. Reduce it using cross-validation, regularization, simpler models, more representative training data and early stopping. Evaluate performance on a held-out test set.',
         'concepts':['noise','unseen','cross-validation','regularization','early stopping','test set']},
        {'id':'ml_2','question':'Explain precision and recall in classification.',
         'reference':'Precision is true positives divided by true positives plus false positives. Recall is true positives divided by true positives plus false negatives. Precision matters when false positives are costly; recall matters when missing positives is costly.',
         'concepts':['true positives','false positives','false negatives','precision','recall']},
    ],
}
