# Notes

## Lecture notes

Mostly Richard McElreath videos

### 'Garden of Forking Data' (Statistical Rethinking)
* https://www.youtube.com/watch?v=R1vcdhPBlXA
* estimate a proportion
* bayesian workflow for an estimator
* estimand: proportion of _ covered by water
	* estimates are always distributions, not points
* sample, e.g. L/W/L/L/W/W/L/W/W
* how should we use the sample? How to produce a summary? How to represent uncertainty?
* Workflow:
	* 1. Define generative model
	* 2. define specific estimated 
	* 3. Design an estimator
	* 4. Test
	* 5. Analyze and summarize
* connect DAG to function
* "explanations with more ways to produce the sample are more plausible"
* Jorge Luis Borges - El Jardin De Senderos Que Se Bifurcan
* Example
	* Four-sided die
	* Five possible globes
	* Assuming the globe is covered 25%, there are three ways to observe "WLW" from three rolls
		* 8 ways (out of 64) if globe is 50% water
		* 9 ways (out of 64) if globe is 75%
	* If water is observed in the sample, the globe can't be all land.
* "things that can happen more ways are more plausible"
* probabilities: non-negative values that sum to one
* "statistics is not for giving you the answer you want, but to tell you what the data justify"
* posterior probability distributions
	* probability densities
	* probability masses
	* posterior distribution vs. posterior predictive
* bayesian clinical trials: stop the trial as soon as you're sure there's therapeutic benefit. Therefore, always update with new data.
	* More important when data is expensive/priceless
* "the estimate is the distribution" - point estimates only when requested / needed for communication
* 1: no minimum sample size
* 2: shape embodies sample size
* 3: no point estimate
* 4: no 'one true interval'
	* infinite possible ranges
	* 50% central: same mass on the left and right
	* nothing magical about 95%
* "always summarize last"
	* do all calculations with full distributions

### Geocentric models (Statistical Rethinking)
* analogy - geocentric models as linear regression
	* it might not be structurally/scientifically accurate, but it can still be predictive
* 'theoria motvs corporvm coelestivm' - gauss' approach to normal error and least-squares estimation ("1809 Bayesian argument")
* "useful family of estimators"
	* "useful when handled with care"
	* special cases: ANOVA, ANCOVA, t-test
* linear models are not mechanistic
* gaussian distribution = mean, dispersion
* "just keep swimming" - fine/good to be a little confused, experience some resistance
* creating a generative model
	* "which variables listen to other variables?"
* weight/height example
	* H -> W
	* W = f(H)
	* height influences weight
	* weight is some function of height
* weight/height with other factors
	* W = f(H, U)
	* W = BH + U
	* U from normal
	* H from uniform
* example priors:
	* weight is more as height goes up
* each data point constrains the distribution

### Categories and Causes (Statistical Rethinking)
https://www.youtube.com/watch?v=GIdwLrW2nNo
* "scientifically justifiable workflow"
* "first law of statistical interpretation"
	* the parameters in a posterior distribution are not independent - they have joint information
* categories defined: discrete, unordered types
	* distinct from ordered types!
* causality: "if you intervene on a variable, which other variables change?"

### Data Science in Government (Monica G. Bobra)
* try to select projects that "measurably improve a business process or service"
* emphasis on interpretable models ("models that people can understand and explain")
* social services example - model to help reduce benefit theft (CDSS - case study and technical paper)
* running examples: social services, clean water
* curricula suggestions
	* "think like a journalist"
	* interpretable, auditable models

### Estimands and Estiplans (Statistical Rethinking)
* https://www.youtube.com/watch?v=sYE8a95x-0E&list=PLDcUM9US4XdNOlqSyhe38US8mFgmqzI14&index=5
* estimand is a goal of what you want
	* estimator some way to figure out how to construct the estimand
	* in a bayesian workflow, a generative model
	* what you get might not be what you wanted - reconsider assumptions, models, etc.
* synthetic data and estimates can be helpful to build confidence in models
* posterior means are distributions
* "always be contrasting" - the overlapping distributions don't tell us about the expected difference
	* add a distribution/curve to show the difference - compute the contrast
* "I'm a scientist, I hate statistics, but there is no other way out but through"
* "the goal is to say, for each height, imagine manipulating sex, holding height constant, what's the change in weight?"
* posterior bowtie
	* distribution of weight differences from women and men at different heights
* vast majority of weight differences can be attributed to height
* a pipeline is not a workflow
* * "linear models do not 'assume' anything"
	* e.g. residuals can take whatever shape they want
	* assumption is not a prior (?)
	* strong inference requires strong assumptions
	* "inference without assumptions is like an opinion without evidence"

### Elemental Confounds / Causal Inference
* https://www.youtube.com/watch?v=lGR7D45Ww38&list=PLDcUM9US4XdNOlqSyhe38US8mFgmqzI14&index=6
* Make DAGS for structural causal models
* "Correlation is common"
	* Waffle House / Divorce example, other spurious correlations
* Confounding: "anything that confuses you about causation"
	* can be omitted and/or included variables
* good and bad heuristics
* "sometimes negative examples are just as useful as positive examples"
* goal is to make transparent causal assumptions, "use logic to derive their consequences"
	* result will be a well-justified estimator
* Sewell Wright 1920 - statistical genetics - path diagrams (the original DAGs)
* "How can we analyze data as if it were from a randomized experiment?" (When there was actually no experiment)
	* Need to understand why experiments work anyway
* Rules of d-separation (direction separation)
* Four elemental confounds: fork, pipe, collider, descendant
* Fork
	* "once I know Z, there is nothing X and Y can tell us, because all the information in X and Y come from Z"
	* example: marriage rate and divorce rate as X and Y. In Waffle House locations / divorce example, Z is the median age of marriage.
	* interrupt the fork by stratifying (can be categorical or parametric)
* simulating interventions - manipulating the generative model
	* "playing god" - remove everything else that influences a variable, and influence it ourselves
	* total interventions vs soft interventions
* 




## Privacy topics


* Week 2 Wed (Obtaining data) — segment on data you *can't* obtain and why
* Week 3 Wed (Data formats) — aggregation as a format: k-anonymity, binning, topcoding
* Week 7 Wed (Estimation and sampling; randomness) — DP as deliberately added noise
	* By-hand exercise: add Laplace noise to a small count query, vary epsilon?
* Week 13 (TBD) — federated learning / private computation?
* Mini-book `09-case-studies.md` - mention 2020 Census DP?
* See https://courses.openmined.org/


## Running examples
* globe toss: estimate % of water
* voter turnout estimate/forecast
* water/electricity/utility usage
* estimate CTA ridership on a given day
* determine if a drug is effective
* which movie to watch with friends
	* which movies have they seen
* which book(s)/article(s) to read next
* population dynamics: births, marriages, deaths, etc.
* "is it safe to release this data to the public?"


## Unstructured jots on what to include

Course description:
Provides an in-depth overview of data science in engineering. Topics include modeling, storage, manipulation, integration, classification, analysis, visualization, information extraction, and big data in the engineering domain.

Miscellaneous topics:
* Recommender systems
* Evaluation metrics (e.g. https://www.byhand.ai/p/ai-eval-equations-you-must-know)
* Moviepass projection flop
  * Mitch Lowe AMA on Reddit - https://www.reddit.com/r/movies/comments/8u00y3/im_mitch_lowe_ceo_of_moviepass_ama/
  * "A Platform for Burning Cash" - https://d3.harvard.edu/platform-digit/submission/moviepass-a-platform-for-burning-cash/
  * Blog post - https://www.residualthoughts.com/2018/03/15/the-numbers-behind-moviepass-and-why-its-probably-doomed/
  * Slate article - https://archive.ph/IxKa9

Miscellaneous exercise ideas:
* data diorama
* de-anonymization challenge
* competition to estimate voter turnout
* portfolio piece - interactive data explainer / data story

What is included in data science?

ACM resources on scoping the field:
* ACM Data Science Task Force, [Computing Competencies for Undergraduate Data Science Curricula](https://dstf.acm.org/DSTF_Final_Report.pdf) (Jan. 2021) — the ACM Education Board's answer to "what parts of data science are computing's contribution." Eleven core computing Knowledge Areas
  * Earlier drafts + conference outreach slides (SIGCSE, ITiCSE, JSM) at https://dstf.acm.org/
* Longbing Cao, [Data Science: A Comprehensive Overview](https://doi.org/10.1145/3076253), *ACM Computing Surveys* 50(3), 2017 — survey
	* Longbing Cao, [Data Science: Challenges and Directions](https://doi.org/10.1145/3015456), *Communications of the ACM* 60(8), 2017 — shorter, more classroom-friendly version
* Victoria Stodden, [The Data Science Life Cycle: A Disciplined Approach to Advancing Data Science as a Science](https://doi.org/10.1145/3360646), *Communications of the ACM* 63(7), 2020 

Learning DS Textbook:
* Data science life cycle
  * ask questions, obtain data, understand data, understand world
* Questions / data scope
  * Instruments protocols
  * Population, access framing, sampling
  * Measurement errors and accuracy
  * Big data pitfalls ("data hubris")
* Simulation and Data Design
* Modeling with Summary Stats
  * Loss minimization
* Dataframes
  * data frames and other common representations
  * subsetting, aggregating, joining, transforming
* Relations and SQL
* Wrangling files
* Wrangling dataframes
* Exploratory data analysis (eDA)
* Data visualizations
* Data sources
  * Text
  * Binary formats
  * Binary formats, APIs, scraping, etc.
* Linear Modeling
* Time series modeling / analysis
  * seasonality
  * stationarity
* Classification

## Related courses: CS 516 (Responsible Data Science and Algorithmic Fairness)
* [CS 516 Spring 2025 syllabus (PDF), Abolfazl Asudeh](https://asudeh.github.io/teaching/archive/cs516spring25/Asudeh-CS516-Spring-2025.pdf)
* [CS 516 Spring 2025 course page](https://www.cs.uic.edu/~asudeh/teaching/archive/cs516spring25/)
* [CS 516 Fall 2025 course page (on Saeid Tizpaz-Niari's site)](https://tizpaz.github.io/teaching/CS516-Fall2025.html)
* [CS 594 Fall 2020 syllabus (PDF), the earlier special-topics version](https://asudeh.github.io/teaching/archive/cs594fall20/CS594_Syllabus_Fall20.pdf)
* [Abolfazl Asudeh, UIC CS profile](https://cs.uic.edu/profiles/asudeh/)
* [*Fairness and Machine Learning* (Barocas, Hardt & Narayanan), the free textbook](https://fairmlbook.org/)

## Etc.

Birthday effect - are people [more likely to die on their birthday](https://pudding.cool/2025/04/birthday-effect/)

[Data Scientist: The Sexiest Job of the 21st Century](https://hbr.org/2012/10/data-scientist-the-sexiest-job-of-the-21st-century)

Study to reproduce: [Did Taylor Swift kill a bunch of people?](https://statmodeling.stat.columbia.edu/2026/04/21/did-taylor-swift-kill-a-bunch-of-people/)

Pudding article - [Words used to teach English Language Learners](https://pudding.cool/2026/07/essential-words/)

Data journalism - [Taller men more likely to be married?](https://www.economist.com/graphic-detail/2026/06/19/the-deceptive-rise-of-the-short-king)

John Tukey 1962, [The Future of Data Analysis](https://www.jstor.org/stable/2237638)

https://cs.uic.edu/undergraduate/data-science-major/

https://www.techtimes.com/articles/322586/20260801/chatgpt-research-habit-cost-hank-green-accuracy-his-brand-was-built.htm

https://correlatesofwar.org

## Misc. TODO

* "extras" page with a list of all the extra stuff
* Check overflow on slide templates (i.e. spilling into footer).
	* 2026-11-09 check of the live decks at 1280 × 720 found content running into the footer band (week 12 is fixed; the PDF's 10% print margin hides all of these):
	* Week 7: 15 list slides, worst "Descriptive vs. Inferential Statistics" (~190px over), "Many Tests, One Fluke" (~130px), "Which Sequence Is Random?" and "Is p < .05 Still Useful?" (~95px)
	* Week 10: 13 slides, worst "Precision, Recall, and AUC for K Classes" (~670px over), "Silhouette Coefficient" (~330px), "Nested Clusters" (~210px), "Counting Sentiment Words" and "When You Have the Answer Key" (~125–145px)
	* Week 8: "Squared Loss vs. Absolute Loss" and "Underfitting and Overfitting" (~15px), three figure slides (~3px), and the code block on "Setup: Cook County Home Sales, 2025" runs ~130px past the right edge
	* Week 1: "Syllabus Overview" and "Random Roll Call" (~3px)
	* PDF only: the References & Credits title sits flush against the top of the page
* Test slides at 16:10 (the classroom projector is 16:10) - check decks at that aspect ratio (letterboxing, footer position, slides that fill the full height).
* clean up ipynb headers
* "ideas" website page with list of studies
* scaffold coding exercises 
* word count analysis dashboard, link analysis dashboard
* Validate CI notebook rendering and post-processing: push a change to a Python slide deck and confirm (a) the `.ipynb` is regenerated, (b) `postprocess_slides.py` runs on it, and (c) unchanged decks reuse their cached notebooks without re-rendering.
* another data science lifecycle - https://medium.com/swlh/complete-life-cycle-of-a-data-science-machine-learning-project-13df81bbd8eb
	* connection to design thinking / design workflow? https://www.nngroup.com/articles/design-thinking/
* ethics in data science mini-book - preregistration process - before "understanding"
* check mobile slide rendering (low-priority)
* Include Christine Julien (Prof. & Head of CS, Virginia Tech), ["Stop Telling Students Computer Science Is Dying"](https://www.insidehighered.com/opinion/views/2026/07/28/stop-telling-students-computer-science-dying-opinion), *Inside Higher Ed*, July 28, 2026 — relevant to "what is data science" and visualization rhetoric
	* h/t [Adam Koehler](https://cs.uic.edu/profiles/koehler-adam/)
* Add color blindness material to visualization decks (week 5 / 6) — e.g. why the default red/green pairing fails, colorblind-safe palettes, etc.
* Look into `raster=True` on the `geom_point` calls in the week 4 "Square Footage vs. Price" build-up. It is there purely for file size: 24,775 points as vector SVG is ~18 MB per figure, and that slide renders five of them (~90 MB); with raster the whole deck's figures come to 1.8 MB.
* TODO review and choose video lecture(s) for week 7 (async days: hypothesis testing; estimation, sampling, randomness). Candidates, links and lengths checked on YouTube 2026-09-26:
	* UC Berkeley Data 8 Sp23, [Lecture 18: Decisions and Uncertainty](https://www.youtube.com/watch?v=nwAz5hVhn3g) (56 min) — hypothesis testing, p-values; *Inferential Thinking* ch. 11
	* UC Berkeley Data 8 Sp23, [Lecture 15: Sampling](https://www.youtube.com/watch?v=hAhGnR1DkFE) (45 min) — random sampling, empirical distributions; ch. 9–10
	* UC Berkeley Data 8 Sp23, [Lecture 23: Confidence Intervals](https://www.youtube.com/watch?v=5Mb9RoO1pXY) (50 min) — bootstrap, estimation; ch. 13
	* MIT 6.0002 (John Guttag), [Lecture 8: Sampling and Standard Error](https://www.youtube.com/watch?v=soZv_KKax3E) (46 min) — MIT OpenCourseWare
	* MIT 18.650 (Philippe Rigollet), [Lecture 7: Parametric Hypothesis Testing](https://www.youtube.com/watch?v=phbw9r1iUDI) (78 min) — MIT OpenCourseWare; most mathematical, likely too heavy
