# Baseline classifier

Train a logistic regression on labels for component and severity and report precision, recall and a confusion matrix.

## Hints

- A scikit-learn Pipeline of TfidfVectorizer and LogisticRegression(class_weight='balanced', max_iter=1000) is a solid baseline for short texts.
- Train one pipeline per field (component, severity) on the training split and predict the test split.
- Print classification_report with zero_division=0 and a confusion_matrix with an explicit labels list so the rows are in a fixed order.

## Explanation

TF-IDF plus logistic regression is cheap, explainable and often hard to beat on short texts, which makes it the right baseline before any LLM. class_weight='balanced' stops the model from simply predicting the most common label. With 22 training reports the numbers are only a demonstration; on real data you would want hundreds per label. A common mistake is reporting accuracy alone, which hides a label the model never predicts; the confusion matrix shows it.

## Checklist

- Train a logistic regression on labels for component and severity and report precision, recall and a confusion matrix
- The vectoriser and classifiers are fitted on the training split only
- Precision, recall and a confusion matrix are shown for component and severity
- pytest passes on a fresh clone
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
