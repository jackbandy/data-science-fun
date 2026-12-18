<!-- Day-by-day detail for /schedule.html: the bullets under each heading, and the collapsed "Source materials" list. -->

<!-- Sections are keyed by `## Week N, Day M`; the date in parentheses is for readers only. Bullets under a heading are that day's topics; bullets under a `### Sources` subheading become the source-materials list. -->

<!-- The "spine" table (units, weeks, dates, class days, notes) lives in _data/schedule.csv, which also feeds the homepage table and the syllabus, so change dates there for a new semester (not here) -->

<!-- Jekyll parses _data/ but ignores .md there; only an _includes/ file can be read as raw markdown. -->

<!-- A day with no section here falls back to its Topic cell in schedule.csv, so this file can be filled in a day at a time. Slide decks and worksheets are linked automatically from the week number, not from here. -->

<!-- Sources lean on five texts, in order of preference: Learning Data Science (learningds.org), The Art of Data Science (bookdown.org/rdpeng/artofdatascience), Data Science: A First Introduction (python.datasciencebook.ca), Principles of Data Science (openstax.org), and this course's own Ethics in Data Science mini-book. -->

## Week 1, Day 1 (2026-08-24)

* Course introduction
* Data science lifecycle

### Sources

* *The Art of Data Science*, [Chapter 1: Data Analysis as Art](https://bookdown.org/rdpeng/artofdatascience/index.html)
* *Ethics in Data Science* (course mini-book), [Chapter 1: Working Toward Wisdom](/ethics-in-data-science/book/01-working-toward-wisdom.html)
* *Computational and Inferential Thinking*, [Chapter 1: What is Data Science?](https://inferentialthinking.com/chapters/01/what-is-data-science)
* *Learning Data Science*, [Chapter 1: The Data Science Lifecycle](https://learningds.org/ch/01/lifecycle_intro.html)
* *Principles of Data Science*, [Section 1.1: What Is Data Science?](https://openstax.org/books/principles-data-science/pages/1-1-what-is-data-science)
* *The Art of Data Science*, [Chapter 2: Epicycles of Analysis](https://bookdown.org/rdpeng/artofdatascience/epicycles-of-analysis.html)

## Week 1, Day 2 (2026-08-26)

* Asking questions

### Sources

* *The Art of Data Science*, [Chapter 3: Stating and Refining the Question](https://bookdown.org/rdpeng/artofdatascience/chapter-question.html)
* *Ethics in Data Science* (course mini-book), [Chapter 2: Ethics in Asking Questions](/ethics-in-data-science/book/02-ethics-in-asking-questions.html)
* Leek & Peng (2015), ["What is the question?"](https://www.science.org/doi/abs/10.1126/science.aaa6146), *Science* 347(6228), 1314-1315
* Cross & Roelofsen (2026), ["Questions"](https://plato.stanford.edu/archives/sum2026/entries/questions/), *Stanford Encyclopedia of Philosophy*

## Week 2, Day 1 (2026-08-31)

* Statistics review
* Python foundations
* Dataframes and Polars

### Sources

* *Learning Data Science*, [Chapter 4: Modeling with Summary Statistics](https://learningds.org/ch/04/modeling_intro.html)
* *Calling Bullshit*, [4.2: Means and Medians](https://www.youtube.com/watch?v=mc-6-v2c4WM) (video, 15 min)
* *Learning Data Science*, [Section 10.1: Feature Types](https://learningds.org/ch/10/eda_feature_types.html)
* *Learning Data Science*, [Chapter 6: Working with Dataframes Using pandas](https://learningds.org/ch/06/pandas_intro.html)
* *Data Science: A First Introduction*, [Chapter 1: Python and Pandas](https://python.datasciencebook.ca/intro.html)
* [Polars user guide](https://docs.pola.rs)

## Week 2, Day 2 (2026-09-02)

* Obtaining data

### Sources

* *Learning Data Science*, [Chapter 2: Questions and Data Scope](https://learningds.org/ch/02/data_scope_intro.html)
* *Calling Bullshit*, [5.3: Big Data Hubris](https://www.youtube.com/watch?v=X0XqnAqvyIk) (video, 6 min)
* *The Art of Data Science*, [Section 2.4: Collecting Information](https://bookdown.org/rdpeng/artofdatascience/collecting-information.html)
* *Data Science: A First Introduction*, [Chapter 2: Reading in data locally and from the web](https://python.datasciencebook.ca/reading.html)
* *Principles of Data Science*, [Section 2.1: Overview of Data Collection Methods](https://openstax.org/books/principles-data-science/pages/2-1-overview-of-data-collection-methods)
* *Ethics in Data Science* (course mini-book), [Chapter 3: Ethics in Obtaining Data](/ethics-in-data-science/book/03-ethics-in-obtaining-data.html)

## Week 3, Day 1 (2026-09-07)

* **No class (Labor Day)**

## Week 3, Day 2 (2026-09-09)

* Data formats
* Wrangling

### Sources

* *Learning Data Science*, [Chapter 8: Wrangling Files](https://learningds.org/ch/08/files_intro.html)
* *Learning Data Science*, [Chapter 9: Wrangling Dataframes](https://learningds.org/ch/09/wrangling_intro.html)
* *Data Science: A First Introduction*, [Chapter 3: Cleaning and Wrangling Data](https://python.datasciencebook.ca/wrangling.html)
* *Learning Data Science*, [Chapter 14: Data Exchange](https://learningds.org/ch/14/web_intro.html)
* *Principles of Data Science*, [Section 2.4: Data Cleaning and Preprocessing](https://openstax.org/books/principles-data-science/pages/2-4-data-cleaning-and-preprocessing)

## Week 4, Day 1 (2026-09-14)

* Exploratory analysis

### Sources

* John Tukey, [We Need Both Exploratory and Confirmatory](https://www.jstor.org/stable/2682991)
* *Learning Data Science*, [Chapter 10: Exploratory Data Analysis](https://learningds.org/ch/10/eda_intro.html)
	* [Section 10.5: Guidelines for Exploration](https://learningds.org/ch/10/eda_guidelines.html)
* *The Art of Data Science*, [Chapter 4: Exploratory Data Analysis](https://bookdown.org/rdpeng/artofdatascience/exploratory-data-analysis.html)

## Week 4, Day 2 (2026-09-16)

* Descriptive statistics

### Sources

* *Learning Data Science*, [Chapter 4: Modeling with Summary Statistics](https://learningds.org/ch/04/modeling_intro.html)
* *Principles of Data Science*, [Section 3.1: Measures of Center](https://openstax.org/books/principles-data-science/pages/3-1-measures-of-center)
* *Computational and Inferential Thinking*, [Chapter 14: Why the Mean Matters](https://inferentialthinking.com/chapters/14/why-the-mean-matters)
	* [Section 14.2: The Rough Size of Deviations from Average](https://inferentialthinking.com/chapters/14/2/variability/#the-rough-size-of-deviations-from-average) (standard deviation as typical distance)
	* [Section 14.2: Standard Units](https://inferentialthinking.com/chapters/14/2/variability/#standard-units) (standardizing, z-scores)
	* [Section 14.2: Chebychev's Bounds](https://inferentialthinking.com/chapters/14/2/variability/#chebychevs-bounds)
	* [Section 14.3: How to Spot the SD on a Bell-Shaped Curve](https://inferentialthinking.com/chapters/14/3/sd-and-the-normal-curve/#how-to-spot-the-sd-on-a-bell-shaped-curve) (68-95-99.7)
* *Computational and Inferential Thinking*, [Chapter 18: Updating Predictions](https://inferentialthinking.com/chapters/18/updating-predictions/) (prior, likelihood, evidence, posterior)
* *Learning Data Science*, [Section 10.2: What to Look For in a Distribution](https://learningds.org/ch/10/eda_distributions.html#what-to-look-for-in-a-distribution)
* *Think Stats* (3rd ed.), [Chapter 1: Exploratory Data Analysis](https://allendowney.github.io/ThinkStats/chap01.html)
	* [Section 1.6: Summary Statistics](https://allendowney.github.io/ThinkStats/chap01.html#summary-statistics)
* *Think Stats* (3rd ed.), [Chapter 2: Distributions](https://allendowney.github.io/ThinkStats/chap02.html)
	* [Section 2.3: Outliers](https://allendowney.github.io/ThinkStats/chap02.html#outliers)
* *Think Stats* (3rd ed.), [Section 4.4: Percentile-Based Statistics](https://allendowney.github.io/ThinkStats/chap04.html#percentile-based-statistics) (quartiles, box plots, robustness)
* Matejka & Fitzmaurice (2017), ["Same Stats, Different Graphs: Generating Datasets with Varied Appearance and Identical Statistics through Simulated Annealing"](https://dl.acm.org/doi/10.1145/3025453.3025912), *Proc. CHI '17*, 1290-1294
	* [Datasets](https://github.com/jmatejka/same-stats-different-graphs)

## Week 5, Day 1 (2026-09-21)

* Descriptive visualization

### Sources

* *Learning Data Science*, [Chapter 11: Data Visualization](https://learningds.org/ch/11/viz_intro.html)
* *Data Science: A First Introduction*, [Chapter 4: Effective Data Visualization](https://python.datasciencebook.ca/viz.html)
* *Principles of Data Science*, [Section 9.1: Encoding Univariate Data](https://openstax.org/books/principles-data-science/pages/9-1-encoding-univariate-data)
* *Fundamentals of Data Visualization*, [Chapter 2: Visualizing Data — Mapping Data onto Aesthetics](https://clauswilke.com/dataviz/aesthetic-mapping.html)

## Week 5, Day 2 (2026-09-23)

* Descriptive visualization

### Sources

* *Learning Data Science*, [Chapter 11: Data Visualization](https://learningds.org/ch/11/viz_intro.html) (continued)
	* [Section 11.1: Choosing Scale to Reveal Structure](https://learningds.org/ch/11/viz_scale.html)
	* [Section 11.2: Smoothing and Aggregating Data](https://learningds.org/ch/11/viz_smoothing.html) (bin width, bandwidth, smoothing)
	* [Section 11.3: Facilitating Meaningful Comparisons](https://learningds.org/ch/11/viz_comparisons.html)
	* [Section 11.5: Adding Context](https://learningds.org/ch/11/viz_context.html)
* *Fundamentals of Data Visualization*, [Chapter 5: Directory of Visualizations](https://clauswilke.com/dataviz/directory-of-visualizations.html)
* *Fundamentals of Data Visualization*, [Chapter 16: Visualizing Uncertainty](https://clauswilke.com/dataviz/visualizing-uncertainty.html)
* *Computational and Inferential Thinking*, [Chapter 7: Visualization](https://inferentialthinking.com/chapters/07/visualization)
* *Calling Bullshit*, [6.5: Glass Slippers](https://www.youtube.com/watch?v=59teS0SUHtI) (video, 9 min)

## Week 6, Day 1 (2026-09-28)

* Visualization rhetoric

### Sources

* Jessica Hullman and Nick Diakopoulos, [Visualization Rhetoric: Framing Effects in Narrative Visualization](https://ieeexplore.ieee.org/abstract/document/6064988)
* *The Art of Data Science*, [Chapter 10: Communication](https://bookdown.org/rdpeng/artofdatascience/chapter-communication.html)
* *Fundamentals of Data Visualization*, [Chapter 17: The Principle of Proportional Ink](https://clauswilke.com/dataviz/proportional-ink.html)
* *Calling Bullshit*, [Misleading Axes on Graphs](https://www.callingbullshit.org/tools/tools_misleading_axes.html)
	* [6.2: Misleading Axes](https://www.youtube.com/watch?v=9pNWVMxaFuM) (video, 8 min)
* *Calling Bullshit*, [The Principle of Proportional Ink](https://www.callingbullshit.org/tools/tools_proportional_ink.html)
	* [6.6: The Principle of Proportional Ink](https://www.youtube.com/watch?v=oNhusd3xFC4) (video, 12 min)

## Week 6, Day 2 (2026-09-30)

* Visualization rhetoric

### Sources

* *Fundamentals of Data Visualization*, [Chapter 23: Balance the Data and the Context](https://clauswilke.com/dataviz/balance-data-context.html)
* *Fundamentals of Data Visualization*, [Chapter 29: Telling a Story and Making a Point](https://clauswilke.com/dataviz/telling-a-story.html)
* *Calling Bullshit*, [Case Study: The Gender Gap in 100m Running Times](https://www.callingbullshit.org/case_studies/case_study_gender_gap_running.html)

## Week 7, Day 1 (2026-10-05)

* Hypothesis testing
* **Asynchronous: video lecture (no in-person meeting)**

### Sources

* *The Art of Data Science*, [Chapter 6: Inference — A Primer](https://bookdown.org/rdpeng/artofdatascience/chapter-inference.html)
* *Principles of Data Science*, [Section 4.2: Hypothesis Testing](https://openstax.org/books/principles-data-science/pages/4-2-hypothesis-testing)
* *Data Science: A First Introduction*, [Chapter 10: Statistical Inference](https://python.datasciencebook.ca/inference.html)
* *Learning Data Science*, [Chapter 17: Theory for Inference and Prediction](https://learningds.org/ch/17/inf_pred_gen_intro.html)
* *Computational and Inferential Thinking*, [Chapter 11: Testing Hypotheses](https://inferentialthinking.com/chapters/11/testing-hypotheses)
* *Calling Bullshit*, [4.3: P Values and the Prosecutor's Fallacy](https://www.youtube.com/watch?v=eesUdFlYMh8) (video, 12 min)

## Week 7, Day 2 (2026-10-07)

* Estimation
* Sampling
* Randomness
* **Week 7 Quiz (in class)**

### Sources

* *Learning Data Science*, [Chapter 3: Simulation and Data Design](https://learningds.org/ch/03/theory_intro.html)
* *Data Science: A First Introduction*, [Chapter 10: Statistical Inference](https://python.datasciencebook.ca/inference.html) (continued)
* *Computational and Inferential Thinking*, [Chapter 9: Randomness](https://inferentialthinking.com/chapters/09/randomness)
* *Computational and Inferential Thinking*, [Chapter 10: Sampling and Empirical Distributions](https://inferentialthinking.com/chapters/10/sampling-and-empirical-distributions)
* *Computational and Inferential Thinking*, [Chapter 13: Estimation](https://inferentialthinking.com/chapters/13/estimation)

## Week 8, Day 1 (2026-10-12)

* Linear regression

### Sources

* *Learning Data Science*, [Chapter 4: Modeling with Summary Statistics](https://learningds.org/ch/04/modeling_intro.html)
* *Learning Data Science*, [Chapter 15: Linear Models](https://learningds.org/ch/15/linear_intro.html)
* *Learning Data Science*, [Chapter 16: Model Selection](https://learningds.org/ch/16/ms_intro.html)
* *Data Science: A First Introduction*, [Chapter 8: Regression II — Linear Regression](https://python.datasciencebook.ca/regression2.html)
* *Principles of Data Science*, [Section 4.3: Correlation and Linear Regression Analysis](https://openstax.org/books/principles-data-science/pages/4-3-correlation-and-linear-regression-analysis)
* *The Art of Data Science*, [Chapter 7: Formal Modeling](https://bookdown.org/rdpeng/artofdatascience/chapter-formal.html)
* *Data 100 Course Notes* (UC Berkeley), [Modeling & SLR](https://ds100.org/course-notes/modeling-slr)
* *Introduction to Modern Statistics*, [Chapter 24: Inference for Linear Regression with a Single Predictor](https://openintro-ims.netlify.app/inf-model-slr.html)

## Week 8, Day 2 (2026-10-14)

* Linear regression, continued: the modeling process so far
* Intro to classification: classes, decision boundaries, and 0-1 loss
* A brief overview of four classifiers: decision trees, naive Bayes, k-nearest neighbors, and support vector machines
* Training, validation, and test sets; cross-validation

### Sources

* *Learning Data Science*, [Chapter 19: Classification](https://learningds.org/ch/19/class_intro.html)
* *Data Science: A First Introduction*, [Chapter 5: Classification I — Training and Predicting](https://python.datasciencebook.ca/classification1.html)
* *Computational and Inferential Thinking*, [Chapter 17: Classification](https://inferentialthinking.com/chapters/17/classification)

## Week 9, Day 1 (2026-10-19)

* Decision trees
* k-nearest neighbors

### Sources

* *Data Science: A First Introduction*, [Chapter 5: Classification I — Training and Predicting](https://python.datasciencebook.ca/classification1.html) (continued)
* *Principles of Data Science*, [Section 6.4: Decision Trees](https://openstax.org/books/principles-data-science/pages/6-4-decision-trees)
* *A Course in Machine Learning*, [Chapter 1: Decision Trees](http://ciml.info/dl/v0_99/ciml-v0_99-ch01.pdf)
* *Introduction to Statistical Learning*, [Chapter 8: Tree-Based Methods](https://www.statlearning.com)
* *Python Data Science Handbook*, [Decision Trees and Random Forests](https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html)
* *StatQuest* (Josh Starmer)
	* [Decision and Classification Trees, Clearly Explained](https://www.youtube.com/watch?v=_L39rN6gz7Y) (video, 18 min)
	* [K-nearest neighbors, Clearly Explained](https://www.youtube.com/watch?v=HVXime0nQeI) (video, 6 min)
* Varada Kolhatkar, *Applied Machine Learning* (UBC CPSC 330)
	* [2.3: Decision Trees](https://www.youtube.com/watch?v=Hcf19Ij35rA) (video, 13 min)
	* [4.2: k-Nearest Neighbours](https://www.youtube.com/watch?v=bENDqXKJLmg) (video, 13 min)
	* [4.3: kNNs continued](https://www.youtube.com/watch?v=IRGbqi5S9gQ) (video, 8 min)

## Week 9, Day 2 (2026-10-21)

* Review: k-nearest neighbors and decision trees (movie-review demo)
* Support vector machines
* Kernels
* **Week 9 Quiz (in class)**

### Sources

* *A Course in Machine Learning*, [Chapter 11: Kernel Methods](http://ciml.info/dl/v0_99/ciml-v0_99-ch11.pdf)
* *Introduction to Statistical Learning*, [Chapter 9: Support Vector Machines](https://www.statlearning.com)
* *Python Data Science Handbook*, [Support Vector Machines](https://jakevdp.github.io/PythonDataScienceHandbook/05.07-support-vector-machines.html)
* Andrew Ng, *Stanford CS229: Machine Learning* (Autumn 2018)
	* [Lecture 6: Support Vector Machines](https://www.youtube.com/watch?v=lDwow4aOrtg) (video, 81 min)

## Week 10, Day 1 (2026-10-26)

* Clustering

### Sources

* *Data Science: A First Introduction*, [Chapter 9: Clustering](https://python.datasciencebook.ca/clustering.html)
* *Principles of Data Science*, [Section 6.2: Classification Using Machine Learning](https://openstax.org/books/principles-data-science/pages/6-2-classification-using-machine-learning)
* *Mining of Massive Datasets*, [Chapter 7: Clustering](https://www.cambridge.org/core/books/abs/mining-of-massive-datasets/clustering/FB78426E9D8D22B74C5EFD7C2B68A91B)

## Week 10, Day 2 (2026-10-28)

* Principal component analysis
* Model evaluation

### Sources

* *Mining of Massive Datasets*, [Chapter 11: Dimensionality Reduction](https://www.cambridge.org/core/books/abs/mining-of-massive-datasets/dimensionality-reduction/BE6D8234ACB467D98B0BA4899D1F5B4C)
* *Python Data Science Handbook*, [Principal Component Analysis](https://jakevdp.github.io/PythonDataScienceHandbook/05.09-principal-component-analysis.html)
* *Learning Data Science*, [Chapter 16: Model Selection](https://learningds.org/ch/16/ms_intro.html)
* *Data Science: A First Introduction*, [Chapter 6: Classification II — Evaluation and Tuning](https://python.datasciencebook.ca/classification2.html)
* *The Art of Data Science*, [Chapter 8: Inference vs. Prediction — Implications for Modeling Strategy](https://bookdown.org/rdpeng/artofdatascience/inference-vs-prediction-implications-for-modeling-strategy.html)
* *Ethics in Data Science* (course mini-book), [Chapter 4: Ethics in Understanding](/ethics-in-data-science/book/04-ethics-in-understanding.html)

## Week 11, Day 1 (2026-11-02)

* **Group project work session (in class)**

## Week 11, Day 2 (2026-11-04)

* Recommendation systems
* **Week 11 Quiz (in SELE 2254)** on [PrairieTest](https://us.prairietest.com)
	* [How to get there](/sele.html)

### Sources

* *Mining of Massive Datasets*, [Chapter 9: Recommendation Systems](https://www.cambridge.org/core/books/abs/mining-of-massive-datasets/recommendation-systems/8E2DDDAEFC644266620945386AB7DFDE)
* *Ethics in Data Science* (course mini-book), [Chapter 5: Ethics in Reporting, Decision-Making, and Problem-Solving](/ethics-in-data-science/book/05-ethics-in-reporting-decisions-solutions.html)

## Week 12, Day 1 (2026-11-09)

* Graphs and relationships

### Sources

* *Mining of Massive Datasets*, [Chapter 10: Mining Social-Network Graphs](https://www.cambridge.org/core/books/abs/mining-of-massive-datasets/mining-socialnetwork-graphs/7389AA5812DBD9ACC0D7A618C27C5060)
* *Network Science* (Barabási), [Chapter 9: Communities](https://networksciencebook.com/chapter/9)
* Girvan & Newman (2002), ["Community structure in social and biological networks"](https://doi.org/10.1073/pnas.122653799), *PNAS* 99(12), 7821-7826
* Granovetter (1973), ["The Strength of Weak Ties"](https://doi.org/10.1086/225469), *American Journal of Sociology* 78(6), 1360-1380
* Banerjee, Chandrasekhar, Duflo & Jackson (2019), ["Using Gossips to Spread Information: Theory and Evidence from Two Randomized Controlled Trials"](https://doi.org/10.1093/restud/rdz008), *The Review of Economic Studies* 86(6), 2453-2490
* Wilder et al. (2021), ["Clinical Trial of an AI-Augmented Intervention for HIV Prevention in Youth Experiencing Homelessness"](https://doi.org/10.1609/aaai.v35i17.17754), *Proceedings of the AAAI Conference on Artificial Intelligence* 35(17), 14948-14956
* Mukherjee, Huang, Neidhardt, Uzzi & Contractor (2019), ["Prior shared success predicts victory in team competitions"](https://www.nature.com/articles/s41562-018-0460-y), *Nature Human Behaviour* 3(1), 74-81, <https://doi.org/10.1038/s41562-018-0460-y>
* Euler (1736), ["Solutio problematis ad geometriam situs pertinentis"](https://scholarlycommons.pacific.edu/euler-works/53/) (the Königsberg bridges paper; published 1741 in *Commentarii academiae scientiarum Petropolitanae* 8, 128-140); video explainer: Dr. Trefor Bazett, ["Euler Paths & the 7 Bridges of Konigsberg"](https://youtu.be/dSK5jTEe-AM?si=z8a-t2AINlz0d-4f)

## Week 12, Day 2 (2026-11-11)

* Community detection
* Network diffusion
* Virus propagation
* Network immunization

### Sources

* Tong et al., "[On the Vulnerability of Large Graphs](https://doi.org/10.1109/ICDM.2010.54)," *ICDM* (2010)
* Cha, Haddadi, Benevenuto & Gummadi (2010), ["Measuring User Influence in Twitter: The Million Follower Fallacy"](https://doi.org/10.1609/icwsm.v4i1.14033), *Proceedings of the International AAAI Conference on Web and Social Media* 4(1), 10-17
* Kim, Jiang, Nakada, Han & Wang (2020), ["Multimodal Post Attentive Profiling for Influencer Marketing"](https://doi.org/10.1145/3366423.3380052), *Proceedings of The Web Conference 2020*, 2878-2884

## Week 13, Day 1 (2026-11-16)

<details markdown="1">
<summary>Guest lecture: Sean MacMullan, Ward Wise</summary>

[**Sean MacMullan**](https://github.com/smacmullan) is an Avondale-based civic technologist whose work uses tech to connect neighbors and drive civic engagement. He'll present [**Ward Wise**](https://www.wardwisechicago.org/), a project from [Chi Hack Night](https://chihacknight.org/) which aims to demystify how Chicago spends money on neighborhood infrastructure. Learn who decides which cracks and potholes get filled, and see how real-world data can reveal their priorities.

[Slides from Sean's Ward Wise presentation](https://docs.google.com/presentation/d/1Tcnw51QDFLAk-AzoaBWzJl04XbvFu_yb1X_2FEK5fHc/edit?usp=sharing).
</details>

## Week 13, Day 2 (2026-11-18)

* A/B testing (flex day)

### Sources

* *Learning Data Science*, [Chapter 3: Simulation and Data Design](https://learningds.org/ch/03/theory_intro.html) (continued)
* *Computational and Inferential Thinking*, [Chapter 2: Causality and Experiments](https://inferentialthinking.com/chapters/02/causality-and-experiments)
* *Computational and Inferential Thinking*, [Chapter 12: Comparing Two Samples](https://inferentialthinking.com/chapters/12/comparing-two-samples)
* *Calling Bullshit*, [3.5: Common Causes](https://www.youtube.com/watch?v=5iVN13tbVNc) (video, 10 min)

## Week 14, Day 1 (2026-11-23)

* Project presentations
	* [🔭1️⃣ Flock Group One](https://docs.google.com/presentation/d/1UQ4vq_D9fDpvULP757ykX_z5d0nVSwMlWXKKCrPZ5dM/edit?usp=sharing)
	* [🏈 Football Group](https://docs.google.com/presentation/d/1BQ6c04vIz8kvf8V-i1GFFvS1VYf55w060CaeaFYvO34/edit?usp=sharing)
	* [🤖📝 "Ed with Ed c̄ AI"](https://docs.google.com/presentation/d/10xQBWvhzxjKBS_2ZDSWoS0LaeswuJIra99nlnGCaoXM/edit?slide=id.p6#slide=id.p6)
	* [🕸️ "Social Media and Society"](https://uic365-my.sharepoint.com/:p:/g/personal/kpate611_uic_edu/IQBhpFQVwNy3T4tGFGAjPDnZAX8G-leWOGrXYhjghRWUsHI?e=i9NCly)
	* [⚽️ Futbol Group](https://docs.google.com/presentation/d/1kljcNDOBEdCEGTMX4iBF1-6L4J5Eklhl-4HgkLGG75U/edit?usp=sharing)

### Sources

* *The Art of Data Science*, [Section 9.1: Principles of Interpretation](https://bookdown.org/rdpeng/artofdatascience/principles-of-interpretation.html)
* *The Art of Data Science*, [Chapter 10: Communication](https://bookdown.org/rdpeng/artofdatascience/chapter-communication.html)
* *Ethics in Data Science* (course mini-book), [Chapter 5: Ethics in Reporting, Decision-Making, and Problem-Solving](/ethics-in-data-science/book/05-ethics-in-reporting-decisions-solutions.html)

## Week 14, Day 2 (2026-11-25)

* **No class (Student Wellness Day)**

## Week 15, Day 1 (2026-11-30)

* Project presentations
	* [🎣 "Phishing Phor Phun"](https://docs.google.com/presentation/d/1PQ4v0ka-EgRT7xdYx_o8dBskP67bb0j0U7VYje25Acg/edit?usp=sharing)
	* [🎰 UFC Fight Analysis Group](https://docs.google.com/presentation/d/182SPB5pGHhIR8Kp58spXwTqTIz6iaTVC42FzkEsahXo/edit?usp=sharing)
	* [🏥 "Socioeconomic Health Disparities"](https://docs.google.com/presentation/d/1uKaetue698CDKZ_fHDNoGamqygI1Cplk63z08pRQ9Qk/edit?usp=drivesdk)
	* [⚖️ "Everybody Votes" (Comparing Democracies)](https://github.com/SaiKamalaksha/cs418-comparing-democracies/tree/main/Checkpoint%207%20-%20Presentation)
	* [🚦 Chicago Traffic Analytics Group](https://docs.google.com/presentation/d/1vE51C3EO5r44cWcKZ2aoc4bjK0U-Vnlgm-gIRrs7mFk/)

### Sources

* *The Art of Data Science*, [Section 9.1: Principles of Interpretation](https://bookdown.org/rdpeng/artofdatascience/principles-of-interpretation.html)
* *The Art of Data Science*, [Chapter 10: Communication](https://bookdown.org/rdpeng/artofdatascience/chapter-communication.html)
* *Ethics in Data Science* (course mini-book), [Chapter 5: Ethics in Reporting, Decision-Making, and Problem-Solving](/ethics-in-data-science/book/05-ethics-in-reporting-decisions-solutions.html)

## Week 15, Day 2 (2026-12-02)

* Project presentations
	* [🏎️ F1 Group](https://docs.google.com/presentation/d/1Ky-mSxeTkzouPoSQAueCtRdG56BH8QsLKSLZM3SPTIE/edit?usp=sharing)
	* [💸 "Economic Trajectories" Group](https://docs.google.com/presentation/d/1lSfzsq5_l0yB3kE5CA6Qu0qcGplcZIi4bysq-Rypzew/edit?usp=sharing)
	* [🔭2️⃣ Flock Group Two](https://onedrive.live.com/:p:/g/personal/405ba8c73517990e/IQBgJRwfW7NeToJV00XJRVOVAe74eAkwfZo7ZeiObuMbBBg?rtime=CNXsYBNL30g&redeem=aHR0cHM6Ly8xZHJ2Lm1zL3AvYy80MDViYThjNzM1MTc5OTBlL0lRQmdKUndmVzdOZVRvSlYwMFhKUlZPVkFlNzRlQWt3ZlpvN1plaU9idU1iQkJnP2U9NDpVZ3pGSkMmc2hhcmluZ3YyPXRydWUmZnJvbVNoYXJlPXRydWUmYXQ9OQ)
	* [🏆 "Personal Exercise and Fitness Analytics"](https://docs.google.com/presentation/d/1UeONcRfIME1A-71VrokaOpvuAwKCQoS8O4ZrQVqZ_h4/edit?usp=sharing)
	* [🪾 "Family Backgrounds and Outcomes"](https://canva.link/30c4g1xkm7uvcvf)

### Sources

* *Learning Data Science*, [Chapter 1: The Data Science Lifecycle](https://learningds.org/ch/01/lifecycle_intro.html) (revisited)
* *Ethics in Data Science* (course mini-book), [Chapter 6: Conclusion](/ethics-in-data-science/book/06-conclusions.html)

## Finals Week, Day 1 (2026-12-07)

* **Final exam, 9:00 to 10:00 am in Lecture Center C1**
	* One reference sheet allowed: a single page of 8.5 x 11 inch paper, front and back
* [Practice Final on PrairieLearn](https://us.prairielearn.com/pl/course_instance/216433): opens at 3:00 pm on Monday, November 30, is worth zero points, and you can take as many variants as you want
* [Sample open-ended questions](/final-exam.html#sample-open-ended-questions)
