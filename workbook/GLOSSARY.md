# CS 418 Workbook Glossary

Print edition of the "Sociotechnical Glossary for Data Science" mini book (docs/ethics-in-data-science/07-glossary.md).

## Access frame
"the collection of elements that are accessible to you for measurement and observation." Ideally the access frame and the [target population](#target-population) consist of the same elements. See also [coverage gap](#coverage-gap). [Source: Lau et al. 2023, sec. 2.2]

## Accuracy
The fraction of observations a classifier labels correctly: $\frac{TP + TN}{TP + FP + TN + FN}$. Accuracy can mislead when some error types matter more than others; see [precision](#precision) and [recall](#recall).

## Adjacency matrix
A matrix that describes a [graph](#graph): "The entry in row $i$ and column $j$ is 1 if there is an edge between nodes $i$ and $j$, and 0 otherwise." [Source: Leskovec et al. 2020, sec. 10.9]

## Alternative hypothesis ($H_a$)
The hypothesis that contradicts the null hypothesis.

## Aristotle's four causes
Four different ways that one thing can explain another thing: the *material cause*, *formal cause*, *efficient cause*, and *final cause* [Source: Falcon 2023]

## Bayes' theorem
A mathematical rule for inverting conditional probabilities: $P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$.

## Bipartite graph
A [graph](#graph) with two groups of nodes, and edges only between the groups. It is the $k = 2$ case of a $k$-partite graph, which "consists of $k$ disjoint sets of nodes, with no edges between nodes of the same set." See also [complete bipartite graph](#complete-bipartite). [Source: Leskovec et al. 2020, sec. 10.1.4]

## Campbell's Law
The notion that social indicator metrics often become corrupt and unreliable when used for high-stakes social decision-making. Examples include standardized test scores (Campbell's example), mortality scorecards for surgeons, and sales quotas tied to compensation. [Source: Campbell 1979; Dranove et al. 2003; Consumer Financial Protection Bureau 2016]

## Causation without pattern
Occasions when one-time causes and effects cannot be replicated, e.g. the meteor which caused the dinosaur extinction. Similarly, one can claim that communication issues caused the Space Shuttle *Challenger* disaster: the decision to launch was made despite known issues and concerns about rubber O-ring performance in cold temperatures. However, this specific event only happened one time, and we have no patterns or repetitions with which to perform more extensive causal analysis (although Nathan Fielder might have ideas). [Source: Andreas and Guenther 2026]

## Classifier
A classifier assigns an observation without a known class (e.g., a new patient) to a class (e.g., diseased or healthy), often on the basis of how similar it is to other observations for which we *do* know the class (e.g., previous patients with known diseases and symptoms). In this context, *classification* means "using one or more variables to predict the value of a categorical variable of interest." See [supervised learning](#supervised-learning) and [training set](#training-set). [Source: Timbers et al. 2024, ch. 5]

## Clique
"a set of nodes with edges between any two of them," e.g. five friends who all know one another. [Source: Leskovec et al. 2020, sec. 10.3.1]

## Cohesion
Within a cluster, cohesion refers to how similar the observations are to one another.

## Common causes
Cases in which an underlying third factor is driving two effects, e.g. summer weather, ice cream sales, drownings. [Source: Andreas and Guenther 2026]

## Common knowledge
Shared awareness about what other people know. That is, not just knowing a proposition/fact, but also having awareness that others know that proposition/fact too (as well as others knowing that *you* know that proposition/fact). Often conflated with mutual knowledge. [Source: Vanderschraaf and Sillari 2023]

## Community
In graph theory or network theory, a community is a small set of nodes with a much higher density of edges between them, compared to the rest of the graph. Communities often overlap; see [overlapping communities](#overlapping-communities). [Source: Leskovec et al. 2020, sec. 10.9]

## Complementary events
Two events where one occurs if and only if the other does not, e.g. heads and tails on a single coin flip.

## Complete bipartite graph ($K_{s,t}$)
A graph that "has two groups of nodes, all possible edges between pairs of nodes chosen one from each group, and no edges between nodes of the same group." $K_{s,t}$ has $s$ nodes in one group and $t$ in the other. [Source: Leskovec et al. 2020, sec. 10.9]

## Conditional probability
The probability of an event $A$ given that another event $B$ has already happened: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$.

## Consent
Permission that is freely given, reversible, informed, enthusiastic, and specific. [Source: Lee and Toliver 2017]

## Covariate
A variable used to help predict an outcome, e.g. weekday, holiday, or weather when predicting daily transit ridership. Lau et al. list "response and covariate" as one of several name pairs for an outcome and its predictor(s). [Source: Lau et al. 2023, sec. 15.1]

## Coverage gap
The part of the [target population](#target-population) that the [access frame](#access-frame) cannot reach. See also [sampling gap](#sampling-gap).

## Cross-validation
A method for choosing a model that repeatedly splits the [training set](#training-set), fitting a model on one part and evaluating it on the held-out part. In $k$-fold cross-validation, the training set is divided into $k$ folds of roughly equal size; each fold in turn acts as a [validation set](#validation-set). [Source: Lau et al. 2023, sec. 16.3]

## Data
Multiple datum.

## Data science lifecycle
A non-linear workflow that involves asking questions, obtaining data, exploring and understanding data, understanding the world, and communicating about results, decisions, and solutions. [Based on Lau et al. 2023, sec. 1.1]

## Data visceralization
An attempt to make data sensory, bodily, or experientially felt in some way. [Source: MIT Media Lab 2014; Wernimont 2022]

## Datum
A single data point, such as a number or symbol.

## Degree
In graph theory, degree refers to the number of edges connected to a node. A [self-loop](#self-loop) adds 2 to its node's degree. See also [in-degree](#in-degree) and [out-degree](#out-degree).

## Degree matrix
"The degree matrix for a graph has $d$ in the $i$th diagonal entry if $d$ is the degree of the $i$th node. Off the diagonal, all entries are 0." [Source: Leskovec et al. 2020, sec. 10.9]

## Dendrogram
A tree diagram of the nested clusters found by [hierarchical clustering](#hierarchical-clustering). Cutting the tree at any height gives a [partitional clustering](#partitional-clustering).

## Density
The fraction of possible edges that are present in a graph, that is, the number of edges present divided by the total number of possible edges.

## Descriptive statistics
Statistics that summarize real data (e.g. through measures of center, spread, and position)

## Designed data
Data collected specifically to address a research question(s), e.g. through surveys, sensors, experiments, or instruments you control. Contrast with [found data](#found-data).

## DIKW pyramid
The data-information-knowledge-wisdom hierarchy, which stacks data, information, knowledge, and wisdom as successive layers. [Source: Rowley 2007]

## Directed graph
A graph in which each edge has a direction, $u \to v$. Leskovec et al. call directed edges "arcs": "A directed graph has a set of nodes and a set of arcs; the latter is a pair of nodes written $u \to v$." See also [in-degree](#in-degree) and [out-degree](#out-degree). [Source: Leskovec et al. 2020, sec. 10.8.1]

## Directionality
Relevant when determining which of two correlated things is the cause and which is the effect, e.g. train's speed and its speedometer needle. [Source: Andreas and Guenther 2026]

## Edge
A connection joining two nodes in a [graph](#graph).

## Efficient cause
The source of change or rest, e.g. for a bronze statue, the art of bronze-casting. One of [Aristotle's four causes](#four-causes). [Source: Falcon 2023]

## Ethics
"Ethics as a discipline explores how the world should be understood, and how people ought to act." [Source: Burton et al. 2017]

## Extrinsic good
Something good for the sake of something else to which it is related, not for its own sake; derivatively good. An *instrumental good* is the common special case in which the relation is a means to an end. Contrast [intrinsic good](#intrinsic-good). [Source: Zimmerman 2026]

## Eudaimonia
Often translated "happiness" or "flourishing." The highest human good, the [telos](#telos) which Aristotle argues is the aim of all human activity: "Every art and every inquiry, and similarly every action and pursuit, is thought to aim at some good" (*Nicomachean Ethics* I.1, 1094a). More than pleasure or satisfaction or a specific state of feeling. "Human good turns out to be activity of soul in accordance with virtue" (*Nicomachean Ethics* I.7, 1097b–1098a). [Source: Aristotle 1925]

## Event
A subset of the sample space $S$, i.e. a set of one or more outcomes we care about, e.g. a coin landing on heads on the first of 14 coin flips.

## Experiment
A designed procedure or process with more than one possible outcome.

## Final cause
A thing's purpose or end, what it is good for. One of [Aristotle's four causes](#four-causes). [Source: Falcon 2023]

## Formal cause
A thing's real-world essence. E.g. for a bronze statue, the actual shape of the bronze. One of [Aristotle's four causes](#four-causes). [Source: Falcon 2023]

## Found data
Data that someone else collected, such as logs, scrapes, or administrative records. Found data are often easier to use, but they may address a different research question than your own. Contrast with [designed data](#designed-data).

## Goodhart's Law
The notion that a measure can stop being a helpful measure when it becomes a target. E.g. acceptance rates, student-teacher ratios, and reported SAT scores can all be moved directly once schools are ranked on them (but that may or may not improve the actual school quality). [Source: Goodhart 1984]

## Granularity
What each record in a dataset represents, e.g. one tap-in, one station-day, or one line-month. Two tables need the same granularity before they can be merged. [Source: Lau et al. 2023, sec. 8.6]

## Graph
A set of nodes (vertices) $V$ and a set of edges $E$, each edge joining two nodes, written $G = (V, E)$. When a graph models a [network](#network), "The entities are the nodes, and an edge connects two nodes if the nodes are related by the relationship that characterizes the network." [Source: Leskovec et al. 2020, sec. 10.1.2]

## Ground truth
The correct label for each observation, recorded by someone who checked, e.g. the species recorded for each penguin at Palmer Station.

## Hierarchical clustering
An approach to clustering that finds a set of nested clusters, which can be drawn as a tree (a [dendrogram](#dendrogram)). Contrast with [partitional clustering](#partitional-clustering).

## In-degree
In a [directed graph](#directed-graph), the number of edges pointing into a node.

## Inferential statistics
Statistics that use a sample to conclude something about the population it was drawn from, e.g. through hypothesis testing and confidence intervals.

## Intercept
In simple linear regression, $\hat{y} = \theta_0 + \theta_1 x$, the intercept $\theta_0$ is the predicted value of $y$ when $x$ is zero.

## Intrinsic good
Something good in its own right, "for its own sake," and not for the sake of something else to which it is related. Contrast [extrinsic good](#extrinsic-good). [Source: Zimmerman 2026]

## Jaccard similarity
A similarity score for binary features: $\frac{N_{11}}{N_{01} + N_{10} + N_{11}}$, where $N_{11}$ counts attributes where both $a$ and $b$ are 1 and $N_{10}$, $N_{01}$ count the attributes where they disagree. Attributes where both are 0 ($N_{00}$) do not count. Compare the [simple matching coefficient](#smc).

## Long format
A table layout with one row per measurement, using key and value columns (e.g. `id`, `year`, `value`). In Polars, `df.unpivot()` turns [wide format](#wide-format) into long format.

## Material cause
What a thing is made of. E.g. for a bronze statue, the bronze. One of [Aristotle's four causes](#four-causes). [Source: Falcon 2023]

## Modularity
A score for a partition of a [network](#network) into communities: "systematic deviations from a random configuration allow us to define a quantity called modularity, that measures the quality of each partition." "The higher is M for a partition, the better is the corresponding community structure," and "the modularity of a partition cannot exceed one." The Louvain algorithm (see [overlapping communities](#overlapping-communities)) finds communities by optimizing modularity. [Source: Barabási 2016, sec. 9.4]

## Multimodal
Describes a distribution with multiple modes (peaks).

## Multiple necessary conditions
Describes a case in which several conditions are required for a given outcome (which one counts as "the" cause?). E.g. a fire needs heat, fuel, and oxygen.

## Mutual knowledge
A proposition is mutual knowledge among people when each person knows that proposition. Often conflated with common knowledge. [Source: Vanderschraaf and Sillari 2023]

## Negative right
A right that entitles its holder to non-interference, obligating others not to act in certain ways, e.g. a right against assault. Contrast [positive right](#positive-right). [Source: Wenar 2026]

## Neighborhood of radius $d$
"The neighborhood of radius $d$ for a node $v$ in a directed or undirected graph is the set of nodes reachable from $v$ along paths of length at most $d$." [Source: Leskovec et al. 2020, sec. 10.9]

## Network
Leskovec et al. give three "essential characteristics" of a social network: "There is a collection of entities that participate in the network"; "There is at least one relationship between entities of the network"; and "There is an assumption of nonrandomness or locality." Social networks "are naturally modeled as graphs"; see [graph](#graph). [Source: Leskovec et al. 2020, sec. 10.1.1–10.1.2]

## Node
One of the entities in a [graph](#graph), also called a vertex.

## Null hypothesis ($H_0$)
The hypothesis assumed true unless the evidence says otherwise.

## Obligation
A moral requirement to perform or refrain from some action. In the Hohfeldian analysis, an obligation (duty) is the correlative of a [right](#right): A has a claim-right that B $\phi$ just when B has an obligation to A to $\phi$. See [positive right](#positive-right) and [negative right](#negative-right). [Source: Wenar 2026]

## Ontology
"As a first approximation, ontology is the study of what there is." Its first task is to "say what there is, what exists, what the stuff of reality is made out of." [Source: Hofweber 2026]

## Out-degree
In a [directed graph](#directed-graph), the number of edges pointing out of a node.

## Outcome
A single possible result of an experiment.

## Overdetermination
Describes situations in which two sufficient causes may occur at once, e.g. two people each empty a full bucket of water onto a small campfire. Which one "caused" the fire to go out?

## Overlapping communities
Communities that share members. In social networks, "Typically, individuals are members of several communities." Many community detection algorithms, including modularity-based ones such as the Louvain algorithm, "force each node into a single community." [Source: Leskovec et al. 2020, sec. 10.9; Barabási 2016, sec. 9.4–9.5]

## $p$-value
The probability of seeing evidence at least as extreme as the observed evidence, if the null hypothesis $H_0$ were true. A result is often considered "statistically significant" when its $p$-value falls below the significance level $\alpha$.

## Partitional clustering
Clustering that divides the observations into one flat set of non-overlapping clusters, as k-means does. Contrast with [hierarchical clustering](#hierarchical-clustering).

## Pasteur's quadrant
Donald Stokes's 2×2 grid that classifies research by two questions: (1) is it a quest for fundamental understanding, and (2) does it consider uses and applications? Pasteur's quadrant (yes to both) is use-inspired basic research; Bohr's quadrant is pure basic research, and Edison's is pure applied research.

## Percentile
One of 100 equal divisions of a dataset; i.e. $n$% of the data is at or below the $n$th percentile.

## Population
The entire group that a statistical sample is drawn from and used to make inferences about. See also [target population](#target-population).

## Positive right
A right that entitles its holder to the provision of some good or service, obligating others to do something for them, e.g. a right to breathable air and potable water. Contrast [negative right](#negative-right). [Source: Wenar 2026]

## Precision
The fraction of positive predictions that are correct: $\frac{TP}{TP + FP}$.

## Predictor variable
The variable used to predict the [response](#response-variable) in a regression, also called the explanatory variable. Lau et al. recommend avoiding the independent/dependent names, noting that many such name pairs "connote a causal relationship." [Source: Lau et al. 2023, sec. 15.1]

## Presupposition
A background claim that must be true in order for a question to have a meaningful answer. [Source: Cross and Roelofsen 2026]

## Principal component analysis (PCA)
An unsupervised statistical method for dimensionality reduction; data are transformed onto a new coordinate system such that the directions (i.e. the principal components) that capture the largest variation in the data can be easily identified. "The projection of each data point onto the principal axes are the 'principal components' of the data." See [unsupervised learning](#unsupervised-learning). [Source: VanderPlas 2016, sec. 5.9]

## Provenance
A chronological record of ownership, custody, and/or location of an object. In the context of data science, data scientists are responsible for tracing knowledge and information back to its sources in data (or even to an individual datum), which can be thought of as provenance.

## Quartile
One of four equal divisions of a dataset — $Q_1$ (25th percentile), $Q_2$ (50th, the median), and $Q_3$ (75th percentile).

## Reachable
"A node $v$ can reach node $u$ if $u$ is in the neighborhood of $v$ for some radius." See [transitive closure](#transitive-closure). [Source: Leskovec et al. 2020, sec. 10.9]

## Recall
The fraction of positive observations that are classified correctly: $\frac{TP}{TP + FN}$. Also called sensitivity or the true positive rate.

## Response variable
The variable being modeled or predicted in a regression, also called the outcome. See [predictor variable](#predictor-variable).

## Right
An entitlement, e.g. "entitlements (not) to perform certain actions, or (not) to be in certain states; or entitlements that others (not) perform certain actions or (not) be in certain states." A right corresponds to an [obligation](#obligation) in others. See [positive right](#positive-right) and [negative right](#negative-right). [Source: Wenar 2026]

## Sample
The actual data at hand, as opposed to the population it is drawn from. Lau et al. define it as "the subset of units taken from the access frame to observe and measure." [Source: Lau et al. 2023, sec. 2.2]

## Sample space
The set of all possible outcomes of an experiment.

## Sampling gap
The part of the [access frame](#access-frame) that could be reached but was not measured. See also [coverage gap](#coverage-gap).

## Self-loop
An edge from a node to itself. A self-loop adds 2 to its node's degree.

## Separation
How distinct a cluster is from other clusters.

## Significance level ($\alpha$)
The threshold, typically 0.05, below which a p-value is considered statistically significant.

## Simple matching coefficient (SMC)
A similarity score for binary features that counts agreements of both kinds: $\frac{N_{00} + N_{11}}{N_{00} + N_{01} + N_{10} + N_{11}}$. Compare [Jaccard similarity](#jaccard), which leaves out $N_{00}$.

## Skewed
Describes a distribution where one tail is longer than the other (right-skewed or left-skewed).

## Slope
In simple linear regression, $\hat{y} = \theta_0 + \theta_1 x$, the slope $\theta_1$ is how much the predicted value of $y$ changes for every one-unit increase in $x$.

## Specificity
The fraction of negative observations classified correctly: $\frac{TN}{TN + FP}$. Also called the true negative rate.

## Spurious regularities
Used to describe when things consistently occur together without one causing the other, e.g. rooster crows every morning before sunrise. [Source: Andreas and Guenther 2026]

## Statistically significant
Describes a result whose p-value falls below the significance level.

## Statistics
Learning from data under uncertainty.

## Supervised learning
Predicting the value of a particular variable (the target) based on the values of other variables. Contrast with [unsupervised learning](#unsupervised-learning).

## Symmetric
Describes a distribution that looks the same on the left and right sides.

## Target population
"the collection of elements comprising the population that you ultimately intend to describe and draw conclusions about." See also [access frame](#access-frame) and [sample](#sample). [Source: Lau et al. 2023, sec. 2.2]

## Teleology
Explanation of something based on its end or purpose, not what came before it to "cause" it. "Nature is a cause, a cause that operates for a purpose" (*Physics* II.8, 199b). Rosenblueth, Wiener, and Bigelow ask what a model or metric "aims" at. [Source: Aristotle 1930, *Physics* II.8, 199b; Rosenblueth et al. 1943]

## Telos
The "end," "goal," or "completion" toward which a thing is directed (root of *teleology*). Another name for the "final cause," the fourth of [Aristotle's four causes](#four-causes): "in the sense of end or 'that for the sake of which' a thing is done, e.g. health is the cause of walking about" *Physics* II.3, 194b. [Source: Aristotle 1930, *Physics* II.3, 194b]

## Testing set
Observations held back from training and used only once, after a model is chosen, to assess how well it predicts new data. "The test data provides an assessment of the prediction error for new observations. It is crucial to use the test set only once, after we have committed to a model." See also [training set](#training-set) and [validation set](#validation-set). [Source: Lau et al. 2023, sec. 16.2]

## Tidy data
Data arranged so that "1. Each variable forms a column. 2. Each observation forms a row. 3. Each type of observational unit forms a table." [Source: Wickham 2014]

## Training set
The observations used to fit a model. In a train-test split, Lau et al. set aside a portion of the data as the [testing set](#testing-set) to stand in for new data, and use the remainder to build the model. See also [cross-validation](#cross-validation). [Source: Lau et al. 2023, sec. 16.2]

## Transitive closure
"The transitive closure of a graph is the set of pairs of nodes $(v, u)$ such that $v$ can reach $u$." It "can have a number of facts equal to the square of the number of nodes of a graph." [Source: Leskovec et al. 2020, sec. 10.9]

## Triadic closure
The tendency for two nodes that share a neighbor to gain an edge between them: "If two people in a social network have a friend in common, then there is an increased likelihood that they will become friends themselves at some point in the future." [Source: Easley and Kleinberg 2010, sec. 3.1]

## Type I error
Rejecting $H_0$ when it is true: a false positive, with probability $\alpha$. E.g. calling a fair coin biased, or thinking there is a wolf when there's actually no wolf.

## Type II error
Failing to reject $H_0$ when it is false: a false negative, with probability $\beta$. E.g. missing a coin that is biased, or thinking there is no wolf when there actually is a wolf.

## Unimodal
Describes a distribution with a single mode (peak).

## Unsupervised learning
Learning that aims to identify patterns and relationships in data, with no target variable and no explicit feedback about whether outputs are correct. [Cluster analysis](#cluster-analysis) is one example.

## Validation set
Observations held back from training and used to select among candidate models or settings, such as a polynomial's degree, rather than to fit the model or to make a final assessment. In [cross-validation](#cross-validation), each held-out fold plays the role of a validation set. Lau et al. describe tools that "break the data into training and validation sets and find the model that has the lowest average validation error across the folds." Contrast with the [testing set](#testing-set), reserved for a single final assessment. [Source: Lau et al. 2023, sec. 16.3]

## Weighted graph
A [graph](#graph) in which each edge carries a number.

## Well-being
How well a person's life is going for that person: "what is non-instrumentally or ultimately good for a person," the goods that make their life worth living. Also called prudential value or welfare. See [intrinsic good](#intrinsic-good). [Source: Crisp 2026]

## Wide format
A table layout that spreads repeated measurements across columns, e.g. one column per year. In Polars, `df.pivot()` turns [long format](#long-format) into wide format.

