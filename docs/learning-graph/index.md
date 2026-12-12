---
title: Learning Graph
description: The Robot Day learning graph of 400 concepts and their dependencies
---

# Learning Graph for Robot Day

[Open Learning Graph Viewer Fullscreen](../sims/graph-viewer/main.html){ .md-button .md-button--primary }

<iframe src="../sims/graph-viewer/main.html" width="100%" height="600px" frameborder="0"></iframe>

This section contains the learning graph for Robot Day. A learning graph
is a graph of the concepts used on this site. Each concept is a node in a
network graph. Concepts are connected by directed edges that show which
concepts must be understood before each concept makes sense.

A learning graph is the foundational data structure for intelligent textbooks that can recommend learning paths.
A learning graph is like a roadmap of concepts to help students arrive at their learning goals.

At the left of the learning graph are the prerequisite or foundational concepts,
such as Energy, Robot and Measurement. They have no outbound edges. They only
have inbound edges from concepts that depend on them. At the far right are the
most advanced concepts, such as the Collision Avoidance Robot, the Robot Corral
and the Study Buddy. To master these concepts you must understand all the
concepts that they point to.

## At a Glance

| Measure | Value |
|---|---|
| Concepts | 400 |
| Dependency edges | 677 |
| Foundational concepts | 9 |
| Taxonomy categories | 15 |
| Longest learning path | 20 concepts |
| Connected components | 1 |

## Course Description

We use the [Course Description](../course-description.md) as
a starting point for the concepts in this learning graph.
Because the course description only covers the original seven tables, the
concepts were drawn from **every markdown page on this site**: the
activities, kits, stations guide, lesson plans, prompts and appendices.

## List of Concepts

We used generative AI to scan the site and build a [Concept List](./concept-list.md)
of the 400 most important concepts, both those named on the pages and those
the pages depend on. Each concept is a short Title Case label of 32 characters or fewer.

## Concept Dependency List

We next used generative AI to create a Directed Acyclic Graph (DAG). DAGs do not have cycles where
concepts depend on themselves. We provide the DAG in two formats. One is a [CSV file](learning-graph.csv) and the other
format is a [JSON file](learning-graph.json) that uses the vis-network JavaScript library format. The vis-network format uses `nodes`, `edges` and `metadata`
elements with edges containing `from` and `to` properties. This makes it easy for you to view and edit the learning
graph using an editor built with the vis-network tools.

## Analysis & Documentation

### Course Description Quality Assessment

This report rates the overall quality of the course description for the purpose of generating a learning graph.

- Course description fields and content depth analysis
- Checks whether the course description has enough depth for 300 to 600 concepts
- Compares the course description against similar courses
- Identifies content gaps and strengths
- Suggests Bloom's Taxonomy learning outcomes

[View the Course Description Quality Assessment](course-description-assessment.md)

### Learning Graph Quality Validation

This report gives you an overall assessment of the quality of the learning graph.
It uses graph algorithms to look for specific quality patterns in the graph.

- Graph structure validation: all 400 concepts are connected
- DAG validation: no cycles detected
- Foundational concepts: 9 entry points
- Indegree distribution analysis
- Longest dependency chains
- Connectivity: one connected component

[View the Learning Graph Quality Validation](quality-metrics.md)

### Concept Taxonomy

In order to see patterns in the learning graph, it is useful to assign colors
to each concept based on the concept type. We used generative AI to
create 15 categories for our concepts and then placed each concept
into a single primary category.

- 15 categories that follow the order of a Robot Day
- Foundational concepts first, event design and teaching ideas last
- Balanced categories (3% to 12% each)
- All categories under the 30% threshold
- Clear 3 to 5 letter abbreviations for use in the CSV file

[View the Concept Taxonomy](concept-taxonomy.md)

### Taxonomy Distribution

This report shows how many concepts fit into each category of the taxonomy.
Our goal is a somewhat balanced taxonomy where each category holds a
similar number of concepts. We also don't want any category to contain
over 30% of our concepts.

- Statistical breakdown
- Detailed concept listing by category
- Visual distribution table
- Balance verification

[View the Taxonomy Distribution Report](./taxonomy-distribution.md)
