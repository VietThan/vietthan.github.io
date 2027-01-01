---
title: "How to Structure an Engineering Bible"
date: 2026-12-31 18:25:02
categories: [tech]
---

Every tech founder, CTO, and team lead cares about "engineering culture". Many quickly realize that the best way to create a strong one is to write it down. Writing clarifies thinking, promotes discussion and alignment, and helps new engineers get up to speed.

Two amazing examples of engineering bibles are the [RFDs at Oxide](https://rfd.shared.oxide.computer/) and the [GitLab Engineering Handbook](https://handbook.gitlab.com/handbook/engineering/). Yet I always thought both were missing a good structure.

Take Oxide. [RFD-595](https://rfd.shared.oxide.computer/rfd/0595) is a great document on the implementation of a plugin, but it is not the same _kind_ of document as [RFD-003](https://rfd.shared.oxide.computer/rfd/0003), which is about how Oxide likes to do hiring. One matters to the whole company, the other to the people working on that plugin, yet both sit in the same numbered list. Oxide alleviates this somewhat with tags, but it is still hard to browse the list and find the important ones. GitLab's handbook is very thorough, but I always end up using the search function because I can't work out how to browse it.

Over the last two years, I've built what can best be described as an "engineering bible" for my engineering organization. As we worked out the kinks, we landed on a structure that I think works well for passing down important lessons, so that knowledge stays accessible to each generation of the organization. I think it could even work outside engineering.

<!-- more -->

## 1. The structure

```
.
├── architecture-decisions/
│   ├── adr-001-write-architecture-decisions/
│   ├── adr-002-write-functional-specifications/
│   ├── adr-003-use-github/
│   ├── adr-004-use-okta-for-staff-tools/
│   ├── adr-005-write-guides-and-best-practices/
│   └── adr-006-use-vonage-for-sms/
├── functional-specifications/
│   ├── fs-001-main-api-service/
│   │   ├── fs-001-01-accounts/
│   │   ├── fs-001-02-authentication/
│   │   │   ├── README.md
│   │   │   ├── login.plantuml
│   │   │   ├── login.png
│   │   │   ├── logout.plantuml
│   │   │   └── logout.png
│   │   └── fs-001-03-outbound-communications/
│   │       ├── fs-001-03-01-outbound-email/
│   │       └── fs-001-03-02-outbound-sms/
│   └── fs-002-asynchronous-worker-service/
├── guides-and-best-practices/
│   ├── gbp-001-rest-api-best-practices/
│   └── gbp-002-postgres-best-practices/
├── incident-reports/
│   └── incident-001-route-failures/
├── partner-integration-profiles/
│   ├── pip-001-callcorp/
│   │   ├── pip-001-01-callcorp-account/
│   │   └── pip-001-02-callcorp-webhooks/
│   └── pip-stripe/
├── product-requirements/
│   ├── ticket-001-main-api-service/
│   └── ticket-002-add-accounts-apis/
└── runbooks/
    └── rb-001-main-api-service/
        ├── rb-001-01-failover.md
        └── rb-001-02-rotate-okta-keys.md
```

Yeap, that's it. Most documents are folders with a `README.md` inside (I've left most of them out above), so diagrams and other files can live right next to the text.

Each category answers a different question, and each one ages differently:

| Type | Prefix | Question it answers | How it ages |
| ---- | -------- | ------------------- | ----------- |
| Architecture decision | `ADR` | Why did we choose this? | Rarely changed; replaced by a newer decision |
| Functional specification | `FS` | What does this system do? | Updated with the system |
| Guide / best practice | `GBP` | How do we usually do this? | Evolves with the organization's consensus |
| Partner integration profile | `PIP` | Who is this partner, and how do we integrate? | Updated with the relationship |
| Incident report | `INCIDENT` | What went wrong? | Frozen once finished, apart from added context |
| Product requirement | `TICKET` / `PRD` | What is this change supposed to do? | Frozen; superseded by newer requirements |
| Runbook | `RB` | What do I do right now? | Must always be correct |

## 2. General principles

**Separate documents by who needs them.** Architecture decisions are usually relevant to the whole organization. Functional specifications and partner integration profiles usually apply to particular teams and products. Guides and best practices matter to an individual engineer's day-to-day work. Runbooks are usually only relevant to those on call. Incident reports and product requirements are usually only relevant to the people who were involved in them.

**Give each category a prefix.** `ADR-006` tells you what kind of document you are about to open. `RFD-006` or `RFC-006` doesn't.

**Number everything.** Numbers make documents easy to reference: "We agreed to this in ADR-010", or "Can you apply GBP-001 to this PR?" They also show the order in which documents were written, which helps when you want to understand how the engineering culture evolved. This is easier to do in a new organization, but an existing team can number its old documents retroactively, by date (or by importance, etc.).

**Different documents age differently.** If you find a product requirement from two years ago that no longer matches reality, that's fine: it is a snapshot of what was intended at the time. If you find a runbook that no longer matches reality, you have a problem. When both live in the same pile, the reader can't tell which pages to trust.

These are principles, not dogma. What matters is that people can find the documents they need.

## 3. The categories

In roughly the order I'd adopt them.

### 3.1. Architecture Decisions (`ADR`)

My site started with only architecture decisions, and if you only adopt one category, it should be this one. It is also the best supported: [Martin Fowler](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html) and [Microsoft](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record) both recommend it, and there is a [whole organization](https://adr.github.io/) dedicated to it.

An ADR records an important, usually org-wide, decision, along with the context and tradeoffs behind it, so that future engineers can understand why it was made.

Look at the first few in the tree above. ADR-001 is the decision to write architecture decisions. ADR-002 and ADR-005 are the decisions to write functional specifications and guides. The bible documents its own creation. Other examples:

- choosing TypeScript over JavaScript
- choosing AWS for cloud hosting
- migrating from ECS to EKS
- deprecating a service in favor of a new one

Don't confuse ADRs with functional specifications. An ADR explains _why_ we made a choice, such as building a service at all. A functional specification describes _what_ that service does.

### 3.2. Functional Specifications (`FS`)

This may be the category with the longest history. It has a [Wikipedia article](https://en.wikipedia.org/wiki/Functional_specification), and Joel Spolsky wrote a [multi-part series](https://www.joelonsoftware.com/2000/10/02/painless-functional-specifications-part-1-why-bother/) on it back in 2000. Even dysfunctional engineering organizations tend to write them, though they may call them something else.

A functional specification describes what a system should do, including its behavior and constraints. It is the document an engineer reaches for when they need to build the system or fix it. Engineers usually write them, but product managers, designers, or anyone else who understands the system well can too.

I find this a useful way to think about them: a bug is a difference between the functional specification and what the system actually does. A new feature is a change to the functional specification (also see product requirements below).

### 3.3. Guides and Best Practices (`GBP`)

This will probably be the most debated category in your engineering bible. The PRs that introduce or change a GBP are the ones where I get the most comment threads, because GBPs can veer into very subjective territory. You won't get everyone to agree. What you need is for everyone to be willing to disagree and commit.

GBPs are not limited to code guidelines. They can also cover things like:

- the pull request process
- what to do in a release freeze
- how to best use AWS SSM Parameter Store
- how to write good database queries

### 3.4. Partner Integration Profiles (`PIP`)

I think this category is underutilized, and it is very important if your organization works with external partners. A PIP describes how your system integrates with a partner's, or how a partner integrates with your system. It can also describe the relationship itself: contact information, SLAs, communication protocols, and so on.

Each partner can have multiple subdirectories, one per integration. For example, if you have a partner called "CallCorp", you might have a PIP for their accounts and another for their webhooks.

It just so happens that my organization has a numbered list of partners, so we use that number in the PIP's name. If yours doesn't, you can use the partner's name instead, like `pip-stripe` in the tree above.

### 3.5. Incident Reports (`INCIDENT`)

Most serious engineering organizations have a process for these, and in some industries they may even be legally required.

An incident report covers what went wrong, the timeline of events, what was done to fix it, the repercussions, and what can be done to prevent it from happening again. It is usually finished after the incident is resolved and then frozen, though you can still add context that comes to light later. Another word for this is a postmortem, but I prefer "incident report" because you can start writing one before the incident is resolved.

It might be a good idea to have both a public and a private version of an incident report. The public version can be shared with customers, while the private version can contain sensitive information that should only be shared internally.

I would also recommend that your static site generator display incident reports in reverse chronological order, separated by year. This makes it easy to find the most recent ones and to see how many incidents happened in a given year.

### 3.6. Product Requirements (`TICKET` / `PRD`)

I almost didn't include this category. To be honest, I haven't had much success with product requirements at work so far, and my thoughts on them are still evolving.

In my head, every ticket asking for a change or a new feature is a product requirement. The functional specification describes the whole system as it should be today. A product requirement is a _delta_ to an FS, which then requires a PR to the code. Once the change ships, the specification is updated and the requirement becomes history.

Product requirements are usually written by product managers or designers, separating the technical implementation from the business needs.

### 3.7. Runbooks (`RB`)

A runbook tells the reader what to do in a specific situation, usually a bad one: a service outage, a security incident, a data breach. It is written step by step, for engineers and support staff who may be under a lot of pressure when they open it.

That is why a runbook must always be correct. When the system changes, the runbook has to change with it.

Link alerts to their runbooks from your monitoring system, so that the on-call engineer can open it with one click. If you have multiple runbooks for different situations, make sure the alert links to the right one.

## 4. How the categories work together

Say your product sends text messages. That one topic would show up in several places:

- **ADR-006** explains why we chose Vonage.
- **FS-001-03-02** describes how outbound SMS works today.
- **A PIP for Vonage** would hold the account contacts, the SLA, and the integration details.
- **A runbook** would tell you what to do when texts stop going out.

You could put all of this on one page called "SMS". But the engineer asking "why Vonage?" and the engineer who is on call at 3am need very different things, and parts of that page would go stale much faster than others.

## 5. Beyond engineering

I said this structure could work outside engineering, so let's try it on a sales team. All seven categories carry over:

| Type | What it could look like in a "sales bible" |
| ---- | ------------------------------------------ |
| Architecture decision | `ADR-004`: Only sell annual contracts |
| Functional specification | `FS-001`: Our sales pipeline, with each stage and what must be true before a deal moves to the next one |
| Guide / best practice | `GBP-002`: How to run a product demo |
| Partner integration profile | `PIP-001`: A reseller, with their commission, their contacts, and who supports the customers they bring in |
| Incident report | `INCIDENT-003`: How we lost our biggest renewal |
| Product requirement | `PRD-007`: Add a security review stage to the pipeline |
| Runbook | `RB-001`: What to do when a key customer threatens to cancel |

The relationships between the categories carry over too. `PRD-007` is a delta to `FS-001`: once the team adopts the new stage, the pipeline document is updated and the requirement becomes history. And when a new salesperson asks why they can't offer a monthly plan, you can send them `ADR-004`.

If you want to try it, start the way we did, with a single folder of architecture decisions. Your ADR-001 can be the decision to write them.