# deepthought-reflection-assignment
# DeepThought CultureTech Ventures – Data Analytics Internship Assignment

## Part A + Part B Submission

---

# Part A: Daily Reflection Decision Tree

## Objective

Create a deterministic reflection tree using three axes:

* Locus (Self / Others / Systems)
* Orientation (Past / Present / Future)
* Radius (Immediate / Short-term / Long-term)

The tree includes:

* 25+ nodes
* Fixed options only
* Reflection nodes
* Bridge nodes
* Final summary node

---

# Reflection Tree (TSV Format)

```tsv
NodeID	Question	Options	NextNode
1	What affected your day the most?	Self|Others|Systems	2|3|4
2	Was it mainly about your actions or emotions?	Actions|Emotions	5|6
3	Was it caused by one person or a group?	One person|Group	7|8
4	Was it due to a rule, process, or environment?	Rule|Process|Environment	9|10|11
5	Did your action help or delay progress?	Helped|Delayed	12|13
6	Was the emotion positive or stressful?	Positive|Stressful	14|15
7	Did the interaction improve trust?	Yes|No	16|17
8	Did the group support your goal?	Yes|No	18|19
9	Did the rule feel fair?	Yes|No	20|21
10	Did the process save time?	Yes|No	22|23
11	Did the environment improve focus?	Yes|No	24|25
12	What should you repeat tomorrow?	Planning|Execution	26|27
13	What should you avoid tomorrow?	Delay|Distraction	28|29
14	How can you preserve this feeling?	Routine|Gratitude	30|31
15	What can reduce the stress?	Rest|Communication	32|33
16	Strengthen relationship through?	Follow-up|Appreciation	34|35
17	How to repair trust?	Apology|Clarity	36|37
18	Use group support for?	Learning|Execution	38|39
19	What blocked support?	Misalignment|Communication	40|41
20	Reflection	Accept and continue	42
21	Reflection	Suggest improvement	42
22	Reflection	Keep process same	42
23	Reflection	Recommend optimization	42
24	Reflection	Maintain setup	42
25	Reflection	Change workspace	42
26	Bridge	Summary	43
27	Bridge	Summary	43
28	Bridge	Summary	43
29	Bridge	Summary	43
30	Bridge	Summary	43
31	Bridge	Summary	43
32	Bridge	Summary	43
33	Bridge	Summary	43
34	Bridge	Summary	43
35	Bridge	Summary	43
36	Bridge	Summary	43
37	Bridge	Summary	43
38	Bridge	Summary	43
39	Bridge	Summary	43
40	Bridge	Summary	43
41	Bridge	Summary	43
42	Bridge	Summary	43
43	Final Summary	Identify one action for tomorrow	END
```

---

# Explanation

This reflection tree helps users analyze their day using a structured deterministic model. Instead of open-ended journaling, it guides the user through fixed decisions using three dimensions:

## Locus

* Self
* Others
* Systems

## Orientation

* Past
* Present
* Future

## Radius

* Immediate
* Short-term
* Long-term

Reflection nodes convert observation into insight, and bridge nodes connect all branches to one final summary node.

This structure improves clarity, consistency, and action planning.

---

# Part B: Simple AI Reflection Agent

```python
def reflection_agent():
    print("Daily Reflection Agent")

    locus = input("What affected your day most? (Self/Others/Systems): ")
    orientation = input("Was it related to Past/Present/Future? ")
    radius = input("Impact level? (Immediate/Short-term/Long-term): ")

    print("\nSummary:")
    print(f"Main Source: {locus}")
    print(f"Time Focus: {orientation}")
    print(f"Impact Range: {radius}")
    print("Tomorrow Action: Choose one improvement and execute it.")

reflection_agent()
```

---

# Submission Message

Submitted assignment for Daily Reflection Tree and AI Reflection Agent.
GitHub repository link attached.

Thank you.
