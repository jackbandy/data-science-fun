# CS 418 Workbook Guiding Questions

## Unit 1: Wrangling

*Weeks 1-3 (Harold Washington Library to Quincy)*

- Sketch Drew Conway's “data science Venn diagram” and label each circle.
- Sketch the stages of the data science lifecycle as a cycle or flow.
- Sketch the 2x2 grid for Pasteur's quadrant and label each quadrant.
- Sketch the Data-Information-Knowledge-Wisdom (DIKW) pyramid and label each level.
- Draw the garden of forking data for a series of coin flips.
- Draw a box plot and label each mark with the five-number summary value it corresponds to.
- Name the Python type of a value for each built-in type covered in class: numbers, strings, lists, tuples, dictionaries, sets, and booleans.
- Write one example of a descriptive statistic and one example of an inferential statistic, and explain the difference.
- Draw the “data tree” used to visualize the different kinds of data, and label each branch.
- Write down Cathy O'Neil's quote about “opinions.”
- Draw the target population, access frame, and sample as nested circles, and label each one.
- List the three main ways of obtaining data, in the order you should try them.
- Sketch a dataframe in wide format and in long format; on each, draw an arrow showing the direction it grows as new data is added.
- List the types of data quality issues.
- Draw the granularity scale from fine-grained to coarse-grained data, with an example at each end.
- Sketch the three steps of “group by.”
- Sketch a pivot: one key on the rows, the other on the columns, one cell per combination.
- Draw the two scope visuals: data that covers the rows a question is about, and data that only partly overlaps them.
- List the data file formats discussed in class.

## Unit 2: Exploring

*Weeks 4-7 (Washington/Wells to Adams/Wabash)*

- Write what EDA stands for, who promoted it, and how it differs from its alternative.
- List the six conventional steps of EDA.
- Name the exploratory methods (and the attribute) built into Polars and pandas for a first look at a dataframe.
- List the six typical steps of scraping a web page.
- Write Bayes' law, and define the prior and the posterior.
- Sketch each common shape of a distribution, and mark where the mean and median fall.
- Write Chebyshev's bound on the share of data within $k$ standard deviations of the mean, and outside it.
- Sketch the four datasets in Anscombe's quartet, and write what all four have in common.
- List Bertin's seven visual variables and the “top five” magnitude channels in Munzner's framework.
- Name a plot for one quantitative feature, for two categorical variables, and for one quantitative and one categorical variable.
- Sketch scatter plots for several values of Pearson's correlation coefficient.
- Sketch a linear, a nonlinear, and a non-monotonic relationship.
- Sketch Simpson's paradox: the same data with and without its groups, with the trend line for each.
- Write down the principle of proportional ink.
- List four things a chart needs so that someone can read it without you there.
- Write the formula to standardize a variable and the formula to normalize it.
- List three explanations other than $X$ causes $Y$ for a strong correlation between two series.
- List the four editorial layers where choices can shape the message of a visualization, and three axis choices that can be misleading.
- List the four kinds of displays for intervals and uncertainty, with one example of each.
- List the four common components of a time series, and sketch additive and multiplicative seasonality.
- Draw a DAG, and draw each of the elemental confounds (fork, pipe, collider, descendant) with $X$, $Y$, and $Z$.

## Unit 3: Modeling

*Weeks 8-10 (Roosevelt to Ashland)*

- Write down a definition of a model, and George Box's quote about “all models.”
- Explain the difference between a mechanistic model and a statistical model.
- Write the average loss $L(\theta, \mathbf{y})$ and explain it in plain language; sketch squared loss and absolute loss against the error $y - \theta$.
- List the four steps to modeling, in order.
- Write the equation for the constant model, simple linear regression, and multiple linear regression.
- Name each LINE criterion and what it requires.
- Sketch a regression model and a classifier, and write what each model predicts.
- Split a dataset into training, validation, and test sets; label each with its share of the data and what it is used for.
- Fill in which fold is validation (V) and which are training (T) in each round of $k$-fold cross-validation.
- Write Jaccard and SMC in terms of $N_{11}$, $N_{10}$, $N_{01}$, and $N_{00}$, and explain which count SMC includes that Jaccard ignores.
- Plot two points, then draw and label the Euclidean and Manhattan distances between them.
- Explain the difference between memorizing and generalizing.
- Sketch a good split and a bad split for a decision tree, and name a metric for how much a split helps distinguish classes.
- Explain how to find the accuracy of guessing a label at random, and why to compare a classifier against it.
- Write what SVM stands for, and sketch data that one straight line can separate and data that needs a kernel.
- Write one strength and one weakness of a decision tree, $k$-NN, and a linear SVM.
- Explain the difference between supervised and unsupervised learning, and name the target variable of a supervised task.
- Sketch where $K$-means ends up after a good run and after a bad run stuck in a local optimum; explain why not to pick the $K$ with the lowest SSE, and name one method for choosing $K$.
- Explain the difference between partitional and hierarchical clustering, and read a dendrogram: which points are most similar, and how many clusters a cut makes.
- Sketch two clusters with high cohesion and high separation, and two with low cohesion and low separation.
- Write two reasons to reduce the number of dimensions in a dataset, and explain who names a principal component: you or PCA.
- Write accuracy, precision, recall, and specificity in terms of the confusion matrix cells; name the cell that precision and recall both ignore, and the other name for recall.
- Label the axes of the ROC and precision-recall curves, and draw a perfect classifier, random guessing, and a “typical” classifier on each; give the AUC of the perfect classifier and of random guessing.

## Unit 4: Adventuring

*Weeks 11-15 (35th/Archer to Midway)*

- Draw the graph for a set of land masses and bridges (one node per land mass, one edge per bridge), and fill in its adjacency matrix and the degree of each node.
- Write Euler's rule for when a walk can cross every bridge exactly once.
- Write a short definition or example of degree, self-loop, in-degree, and out-degree.
- Write a short definition or example of a directed graph, a weighted graph, and a complete bipartite graph.
- Draw the complete bipartite graph $K_{m,n}$ for small values of $m$ and $n$.
- Explain triadic closure: which missing edge in a friendship graph is most likely to form next, in terms of shared friends.
- Draw a graph from your project's data or concepts, and write what a node is and what an edge means.
- Explain the meaning of an estimate, in your own words.
- Explain the meaning of a model, in your own words.
- Explain the meaning of slop, in your own words.
- Explain the meaning of a network, in your own words.
- Explain the meaning of a community, in your own words.
- Explain the difference between a network, a community, and a clique.
- Explain the meaning of a weak tie, and why weak ties can be important.
- Sketch the data science lifecycle from memory.
- For each project presentation, note at least one finding that stood out and at least one question for the group.
