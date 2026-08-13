# Multiparameter-Clogging-Index
Reproducible Python workflows accompanying the study:

Development and validation of a multiparameter Clogging Index for riverbed clogging assessment

This repository contains the analytical workflows used for the development and validation of a multiparameter Clogging Index (CI) for riverbed clogging assessment. The workflow combines non-parametric statistical analyses and multivariate methods to evaluate parameter relationships, assess differentiation among clogging conditions, and classify the investigated river sites into five Clogging Index classes (CI₁–CI₅).

Analysis workflow
1. Spearman rank correlation

Spearman's rank correlation is used to evaluate the strength and direction of monotonic relationships among the investigated parameters and indicators. The analysis supports the assessment of parameter associations and potential redundancy.

The corresponding implementation is available in the related repository:

Riverbed-Clogging-Reference-Values

2. Clogging Index classification

The CI classification procedure assigns the investigated river sites to five clogging classes (CI₁–CI₅), representing a gradient from lower to higher riverbed clogging conditions.

Script:

CI_classification.py

3. Kruskal–Wallis test

The Kruskal–Wallis test is used to evaluate whether individual parameters exhibit statistically significant differences among the five CI classes. Epsilon-squared (ε²_H) is additionally used to quantify the magnitude of class differentiation.

Script:

kruskal_wallis_CI_class_discrimination.py

4. Dunn post-hoc test

Dunn's post-hoc test is used to identify which pairs of CI classes exhibit significant differences following the global Kruskal–Wallis assessment. Multiple comparisons are adjusted using the Holm correction.

Script:

dunn_posthoc_CI_classes.py

5. Principal Component Analysis

Principal Component Analysis (PCA) is used to explore the multivariate structure of the dataset and relationships among parameters contributing to the clogging gradient. Components with eigenvalues greater than 1 are retained according to the Kaiser criterion.

The corresponding PCA workflow is available in:

Riverbed-Clogging-Reference-Values

Repository structure
```text
Multiparameter-Clogging-Index/
│
├── data/
│   └── README.md
│
├── scripts/
│   ├── CI_classification.py
│   ├── kruskal_wallis_CI_class_discrimination.py
│   └── dunn_posthoc_CI_classes.py
│
├── .gitignore
├── LICENSE
└── README.md
```

Related repository

Additional reproducible Python workflows used in the underlying riverbed clogging assessment, including Spearman rank correlation and PCA, are available in:

Riverbed-Clogging-Reference-Values

Citation

If you use this repository, its code, or the Clogging Index methodology in your research, please cite the accompanying study:

Aybar Galdos et al. Development and validation of a Multiparameter Clogging Index for riverbed clogging assessment.

Full bibliographic information and DOI will be added upon publication.

License

The source code in this repository is available under the MIT License. See the LICENSE file for details.

Academic use of the methodology should acknowledge and cite the accompanying study described above.
