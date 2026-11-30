---
layout: default
title: Final Exam Practice
show_last_updated: true
extra_css:
  - /css/final-exam.css
---

# Final Exam Practice

The final exam is on Monday, December 7, from 9:00 to 10:00 am in Lecture Center C1. It has about 20 to 30 multiple choice questions, followed by a few open-ended questions.

## Logistics

- You may bring one reference sheet: a single page of 8.5 x 11 inch paper, front and back.
- The final exam will use questions from PrairieLearn. About 80% are variants of questions from the homeworks and quizzes, and the other 20% apply the same concepts to new examples.
- The [Practice Final on PrairieLearn](https://us.prairielearn.com/pl/course_instance/216433) opens at 3:00 pm on November 30, 2026. It is worth zero points, and you can take as many variants as you want.

## Sample open-ended questions

The open-ended questions come in three types: project approaches, attention checks, and conceptual checks.

### Project approaches

- Suppose the Bears win the Super Bowl in 2027, and a group in CS 418 in 2037 is curious to know whether more children born in Illinois after the win were named after Bears players. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.
- Suppose a group in CS 418 is curious to know how much Cubs home games change boardings at the Addison Red Line station. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.
- Suppose a group in CS 418 is curious to know whether properties/homes/condos that are closer to an 'L' station sell for more money in Cook County. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.
- Suppose a group in CS 418 is curious to know whether more people are moving out of Illinois than moving in. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.
- Suppose a coffee shop near campus choose between two versions of its loyalty app, and is curious to know which version brings customers back more often. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.
- Suppose a group in CS 418 is curious to know how Chicago's 77 community areas would group together based on how residents get to work. Describe how you would address this question, including: a dataset you would want and one example row from it, the metrics you would compute, and one visualization you would make.

### Attention checks

- A data scientist fits a linear model to the Olympic 100 m winning times for men and another for women, then uses the models to predict that the women's winner will be faster than the men's at the 2156 Olympics. The women's model also predicts a winning time under 5 seconds at the 2340 Olympics. Both fits use the real times through 2004. What would you say to the data scientist?

    ![Olympic 100 m winning times, men in gray from 1900 and women in orange from 1928, each with a straight fitted line through 2004. Dashed extensions of both lines descend until they meet at about 8.1 seconds in the 2150s, labeled "The lines cross: women win in 2156?". Hollow dots for 2008 to 2024 show men near 9.6 to 9.8 seconds and women near 10.6 to 10.8 seconds.](/assets/olympics-100m/olympics-100m-2156.svg){: style="max-width: 600px; width: 100%;"}

    Based on Tatem et al., ["Momentous sprint at the 2156 Olympics?"](https://doi.org/10.1038/431525a), *Nature* (2004), and Bergstrom and West, [*Calling Bullshit*](https://www.callingbullshit.org/case_studies/case_study_gender_gap_running.html).

- A data scientist fits a linear regression model to one store's daily sales for November 2025 and projects that sales will double by January. The chart below is the figure they published. What would you say to the data scientist?

    ![Daily sales for one store from November 1, 2025 to January 31, 2026, in dollars on a y-axis running from 0 to about 33,000. Gray dots sit between about 8,800 and 14,600 through November, with a single spike to about 29,000 on Black Friday. An orange line fitted to the November dots runs from about 9,000 on November 1 to 14,800 on November 30, then continues dashed to a marked point at 27,574 on January 31, labeled "the fitted line reaches 27,574 a day by January 31".](/assets/sales-seasonality/november-sales-extrapolation.svg){: style="max-width: 600px; width: 100%;"}

- Chicago districts with more surveillance cameras report more crimes. A data scientist reviews supporting data and concludes that the cameras cause crime. What would you say to the data scientist?
- A CS 418 project group asks 40 classmates how often they eat each of 20 foods, then tests each food for a link to final exam scores. Blueberries come out at p = .04, and the group reports that "Blueberries boost grades." What would you say to the group?
- A neighborhood newsletter reports that the UIC-Halsted 'L' stop draws nearly three times the entries of the Diversey stop, and prints the chart below. What would you say to the data scientist who made it?

    ![Median 2019 weekday entries at two 'L' stops, drawn as two bars on a y-axis that runs from 5,000 to 7,500: Diversey at 5,680 in gray, UIC-Halsted at 6,993 in orange. Because the axis starts at 5,000, the orange bar is nearly three times as tall as the gray one.](/assets/viz-basics/truncated-baseline-bars.svg){: style="max-width: 600px; width: 100%;"}

- A spam filter is 95% accurate on a test set of 10,000 emails, of which 9,500 are legitimate and 500 are spam.

    | Test set | Filter flags as spam | Filter passes through |
    | --- | --- | --- |
    | Spam (500) | 450 | 50 |
    | Not spam (9,500) | 450 | 9,050 |

    A data scientist reports that the filter achieves 95% accuracy and recommends shipping it. What would you say to the data scientist?

- A data scientist has 13 datasets of 142 (x, y) points each. All 13 datasets have the same means (54.3 for x, 47.8 for y), the same standard deviations (16.8 and 26.9), and the same correlation (−0.06). The data scientist concludes that all 13 datasets capture the same relationship. What would you say to the data scientist?
- In 2014, Facebook researchers reported an experiment on 689,003 users ([Kramer, Guillory, and Hancock](https://doi.org/10.1073/pnas.1320040111), *PNAS*). When "positive" posts were reduced in people's News Feeds, the percentage of positive words in their own status updates fell. The reduction in positive words was 0.1 percentage points compared with the control group (p < .001, Cohen's d = 0.02). A data scientist reads the result and concludes that the News Feed has a strong effect on how people feel. What would you say to the data scientist?
- A CS 418 project group pilots a free tutoring program with 30 students. The 15 tutored students score 12 points higher on the final than the 15 who were not tutored, with p = .13. The group concludes that tutoring has no effect and recommends canceling the program. What would you say to the group?

### Conceptual checks

- Cathy O'Neil writes, "Models are opinions embedded in mathematics" (*Weapons of Math Destruction*, 2017). What does this mean?
- Is this a triangle? What does your answer have to do with data science?

    ![An equilateral triangle on a golden-ratio canvas.](/assets/triangles/00-triangle-best.svg){: style="max-width: 300px; width: 100%;"}

- George Box wrote, "Essentially, all models are wrong, but some are useful" (Box and Draper, 1987). What does this mean? What makes a wrong model useful?
- On Homework 8, the class median estimate of Illinois voter turnout was 49.6%, and the provisional actual turnout was 46.4%. Is the class median a model? Explain why or why not.

    ![Swarm plot of 66 class estimates of Illinois voter turnout for November 3, 2026, one orange dot per estimate on an axis from 20% to 100%. Most dots cluster between about 43% and 56%, with single outliers near 36% and at 100%. A vertical line marks the class median, 49.6%, and below the dots a short interval spanning 44.4% to 47.9% marks the provisional actual turnout, 46.4%.](/assets/estimation-visuals/vox-classis-turnout-actual.svg){: style="max-width: 600px; width: 100%;"}

- What is the difference between a network and a community?
- What is a weak tie, and why do weak ties matter?
- What is the difference between statistical significance and practical significance? Give an example of a difference that is one but not the other (it can be made-up).
- The DIKW pyramid includes data, information, knowledge, and wisdom. What does each layer mean? What, if anything, is left out?
- John Tukey called exploratory data analysis "an attitude, a state of flexibility, a willingness to look for those things that we believe are not there, as well as those we believe to be there" (*The Collected Works of John W. Tukey*, Vol. IV, 1986). How is exploratory analysis different from confirmatory analysis? What would you add to Tukey's definition?
