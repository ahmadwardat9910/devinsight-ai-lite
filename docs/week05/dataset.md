# Week 05: Dataset and method

## Source and license
All texts are fictional and were written with AI assistance (Claude) for this
training project. They contain no real users or personal data, and may be used
freely within this project.

## Label rules
| Label | Use it when |
|-------|-------------|
| bug | Something that exists gives a wrong result, fails or crashes |
| feature | Something new is requested |
| performance | It works, but is too slow or uses too many resources |
| documentation | The problem is in guides, the README or code comments |

If a slow action ends in an error, label it `bug`.

## Method
TF-IDF (single words and pairs) with Logistic Regression in one pipeline, so the
vocabulary is learned from training text only. Reworded versions of one problem
share a group and stay in the same split. C is chosen on the development set; the
test set is used for the final report only.

## Reproduce
    pip install -r requirements.txt
    python scripts/build_dataset.py
    python scripts/train.py

The model is saved to `models/category.joblib`. Load only model files you created:
loading an untrusted joblib file can run code.

## Limitations
- The dataset is small, synthetic and written in one style, so the scores probably
  overstate or poorly predict performance on real reports.
- The test set is small: one error changes a class score noticeably.
- English only.
- Words the model never saw carry no information.

Results and wrong predictions: [results.md](results.md)

## Error analysis
In the first run the model beat the majority-class baseline clearly, but it is
not reliable enough to decide alone, so the application should only suggest a
category that the user can change.

- `performance` was the weakest class. Several reports describe slowness with words
  that appear nowhere in the training texts.
- `bug` had low recall: failures are described in very different ways and share few words.
- `feature` had the highest recall, probably because requests often start alike
  (add, allow, let).

The test results were not used to change the data or the settings. Next steps would
be more varied, real and permitted examples for each class.
