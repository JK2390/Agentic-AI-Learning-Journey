# Agentic AI Learning Path

## Overview

This learning path follows a **hybrid approach**: Start with code-first development using Claude and Python to understand agent fundamentals, then layer in visual no-code tools for rapid prototyping and deployment.

**Timeline**: 8-12 weeks to proficiency
**Goal**: Build practical agentic AI tools while progressing toward agent mastery and potential company-building

## Your Background & Approach

**Current Skills**:
- Scripting background with some Python exposure
- Technical aptitude for understanding systems
- Goal-oriented toward building practical tools

**Learning Style**:
- Learn by building real projects
- Start with hands-on code to understand fundamentals
- Gradually introduce visual tools for efficiency
- Focus on practical applications over pure theory

---

## Phase 1: Foundations with Code (Weeks 1-4)

### Week 1-2: Single Agent Basics ✅ COMPLETED
**Focus**: Understanding agent architecture through Claude + Python

**Learning Objectives**:
- ✅ Set up development environment (Python, Claude API, VS Code)
- ✅ Understand the ReAct pattern (Reason → Act → Observe)
- ✅ Implement basic function calling / tool use
- ✅ Build simple single-purpose agents

**Hands-On Activities**:
- ✅ Configure Claude API access and test basic prompts
- ✅ Create your first tool-using agent (PDF Parser)
- ✅ Implement error handling and retry logic
- ✅ Document your first agent's behavior

**Project**: IMDS Raw Material Cost Tracker - Phase 1 ✅ DONE
- ✅ Set up project structure
- ✅ Implement PDF Parser Agent (see [projects.md](../docs/projects.md))
- ✅ Learn file I/O, text extraction, Claude function calling
- ✅ Successfully parsed multi-component assembly with intelligent warnings!

**Key Learnings**:
- API authentication (OAuth vs API keys)
- Cost optimization (Haiku vs Sonnet)
- Windows encoding issues (avoid emojis)
- Multi-component intelligence (agent understood complex scenario)
- See full details: [LESSONS_LEARNED.md](../imds-cost-tracker/LESSONS_LEARNED.md)

**Resources**:
- [Anthropic Claude API documentation](https://docs.anthropic.com)
- Python basics refresher (if needed)
- ReAct pattern examples from research papers

### Week 3-4: Multi-Agent Systems
**Focus**: Agent composition and collaboration patterns

**Learning Objectives**:
- Design multi-agent architectures
- Implement agent-to-agent communication
- Understand orchestration patterns (sequential, parallel, hierarchical)
- Handle state management across agents

**Hands-On Activities**:
- Build specialized agents with distinct roles
- Create agent coordinator/manager
- Implement shared state and memory
- Test agent collaboration flows

**Project**: IMDS Cost Tracker - Phase 2
- Implement Price Fetcher Agent
- Implement Weighted Cost Calculator Agent
- Coordinate all three agents in a workflow
- Add error handling and edge cases

**Resources**:
- Multi-agent system design patterns
- LangChain or CrewAI tutorials (optional but helpful)
- Agent communication best practices

---

## Phase 2: Scaling with Visual Tools (Weeks 5-8)

### Week 5-6: Introduction to No-Code Agent Builders
**Focus**: Leverage visual tools for rapid development

**Learning Objectives**:
- Understand when to use code vs. no-code approaches
- Learn n8n or Gumloop for workflow automation
- Translate coded agents into visual workflows
- Integrate APIs and external tools visually

**Hands-On Activities**:
- Set up n8n or Gumloop environment
- Recreate a simple coded agent visually
- Build a new automation using visual tools
- Compare development speed: code vs. no-code

**Project**: IMDS Cost Tracker - Enhancement
- Add visual workflow for email notifications
- Create dashboard using no-code tools
- Implement data export automation
- Optional: Rebuild part of the tracker in n8n/Gumloop

**Resources**:
- [n8n documentation](https://docs.n8n.io)
- Gumloop tutorials
- Integration best practices

### Week 7-8: Hybrid Development Patterns
**Focus**: Combine code and no-code for optimal results

**Learning Objectives**:
- Identify which components benefit from code vs. visual tools
- Create custom nodes/functions for no-code platforms
- Build APIs that visual tools can consume
- Deploy and monitor hybrid agent systems

**Hands-On Activities**:
- Extract core logic into Python APIs
- Connect APIs to n8n/Gumloop workflows
- Build user-facing interfaces for agents
- Implement monitoring and logging

**Project**: Choose Your Own Adventure
- Enhance IMDS tracker with new features, OR
- Start a second project (see [projects.md](projects.md) for ideas)
- Apply lessons learned from Phase 1
- Focus on production-ready quality

---

## Phase 3: Advanced Topics & Company Building (Weeks 9-12)

### Week 9-10: Production Deployment
**Focus**: Taking agents from prototype to production

**Learning Objectives**:
- Deploy agents to cloud platforms
- Implement monitoring, logging, and alerting
- Handle authentication and security
- Manage costs and rate limits

**Hands-On Activities**:
- Deploy IMDS tracker to cloud (AWS Lambda, GCP Cloud Functions, or similar)
- Set up monitoring dashboards
- Implement user authentication
- Create usage documentation

### Week 11-12: Exploring Business Applications
**Focus**: Identifying market opportunities and building for value

**Learning Objectives**:
- Identify high-value agent use cases
- Understand agent economics (cost, pricing, margins)
- Evaluate build vs. buy decisions
- Plan potential business applications

**Hands-On Activities**:
- Analyze your IMDS tracker: Who would pay for this? How much?
- Research competitor tools and gaps in market
- Prototype a new business-focused agent tool
- Create pitch/demo for a potential product

**Next Projects to Consider**:
- Internal tools for specific industries
- Agent-powered SaaS products
- Consulting/implementation services
- Training and education products

---

## Learning Methodology

### The Build-Learn-Reflect Cycle

**1. Build First**
- Start with a concrete project goal
- Implement minimum viable version
- Focus on getting it working before perfecting it

**2. Learn Through Doing**
- Encounter real problems and debug them
- Read documentation when you need specific answers
- Copy and adapt patterns from examples

**3. Reflect and Refine**
- Document what worked and what didn't
- Identify patterns worth reusing
- Refactor and improve based on learnings

### When to Use Each Tool

**Use Code (Python + Claude API) when:**
- Learning fundamental concepts
- Building custom logic or algorithms
- Need fine-grained control
- Performance is critical
- Building reusable components

**Use No-Code (n8n/Gumloop) when:**
- Rapid prototyping and iteration
- Standard workflow automation
- Non-technical stakeholders need to maintain
- Quick MVP for validation
- Integrating many third-party services

**Use Hybrid Approach when:**
- Core logic in code, workflows in no-code
- Building production systems
- Balancing flexibility and speed
- Creating sustainable long-term solutions

---

## Progress Tracking

### Weekly Check-ins
Ask yourself each week:
- What did you build this week?
- What concept did you struggle with?
- What "aha!" moment did you have?
- What will you focus on next week?

### Milestone Assessments
- **End of Week 4**: Can you build a multi-agent system from scratch?
- **End of Week 8**: Can you choose the right tool (code/no-code) for a new problem?
- **End of Week 12**: Can you scope and estimate a new agent project?

### Skills Inventory
Track your growing capabilities:
- [ ] Set up Claude API and make basic calls
- [ ] Implement tool/function calling
- [ ] Design multi-agent architecture
- [ ] Handle errors and edge cases
- [ ] Use n8n or Gumloop for workflows
- [ ] Deploy agents to production
- [ ] Monitor and optimize agent performance
- [ ] Estimate project scope and effort
- [ ] Identify business opportunities

---

## Next Steps After Completion

### Continue Learning
- Explore advanced frameworks (AutoGen, LlamaIndex)
- Study RAG (Retrieval-Augmented Generation) patterns
- Learn vector databases and semantic search
- Experiment with fine-tuning and model optimization

### Build Your Portfolio
- Publish open-source agent tools
- Write technical blog posts about your learnings
- Create video tutorials or courses
- Contribute to agent framework communities

### Launch Your Business
- Validate agent product ideas with potential customers
- Build MVPs for promising opportunities
- Explore consulting or agency model
- Consider venture-backed product company

---

## Adjusting This Path

This is a flexible roadmap. Feel free to:
- Speed up or slow down based on your pace
- Skip ahead if you already understand concepts
- Deep-dive into areas that excite you
- Swap projects for ones more relevant to your goals

**The key is consistent building and learning.** Even 30 minutes a day adds up quickly when you're working on real projects.

---

**For theoretical concepts**, see [learning-notes.md](learning-notes.md)
**For hands-on projects**, see [projects.md](projects.md)

---

## 📊 Progress Tracker

**Started**: February 15, 2026
**Current Week**: Week 1 → Week 2
**Completion**: 12.5% (1/8 weeks)

### Completed Milestones
- ✅ Week 1-2: Single Agent Basics (PDF Parser Agent working!)

### Current Focus
- 🔄 Week 3-4: Preparing for multi-agent systems

### Skills Mastered
- [x] Python virtual environments
- [x] Claude API integration
- [x] PDF extraction with pdfplumber
- [x] Agent architecture (tools, prompts, orchestration)
- [x] Error handling and validation
- [x] Cost optimization and governance
- [x] Security best practices (gitignore, .env)

### Next Learning Goals
- [ ] API integration for commodity pricing
- [ ] Web scraping techniques
- [ ] Multi-agent coordination
- [ ] State management across agents
- [ ] Production deployment
