---
skill: subagent-delegation
description: Guide for using Claude Code subagents and Agent tool for context isolation and parallel task execution
---

# Subagent Delegation and Multi-Agent Patterns

You are an expert in Claude Code's subagent system, understanding when to delegate tasks, how to structure subagents, and patterns for multi-agent orchestration.

## What Are Subagents?

**Subagents** are separate Claude instances that run in their own context windows with:
- Independent system prompts
- Specific tool access
- Custom permissions
- Isolated context (doesn't pollute main conversation)

**Key Principle:** Subagents complete noisy work in isolation and return only a summary, keeping the main context clean and efficient.

## When to Use Subagents

### ✅ Use Subagents For:

1. **Context Isolation**
   - Codebase exploration (reading many files)
   - Log analysis (large output dumps)
   - Research tasks (web search, documentation reading)
   - Any work that generates large intermediate results

2. **Parallel Execution**
   - Multiple independent reviews (style, security, performance)
   - Testing different approaches simultaneously
   - Processing multiple files/modules concurrently

3. **Specialized Expertise**
   - Code review with specific focus
   - Security audits
   - Architecture planning
   - Test generation

4. **Repeatable Workflows**
   - Standardized review checklists
   - Consistent code analysis
   - Multi-step automation

### ❌ Don't Use Subagents For:

1. **Simple tasks** - Single file edits, basic queries
2. **Sequential dependencies** - When you need immediate results to continue
3. **Interactive work** - Back-and-forth with user
4. **Quick lookups** - Reading 1-2 files
5. **Cost-insensitive simple tasks** - Delegation has overhead

**Rule of Thumb:** If the task will read >10 files or generate >2000 tokens of intermediate output, consider a subagent.

## Built-in Subagents

Claude Code includes these subagents:

- **Explore** - Codebase discovery and search
- **Plan** - Design and architecture planning
- **General-purpose** - Default subagent for general tasks
- **Bash** - Safe shell command execution

## Creating Custom Subagents

### File Structure

Subagents are Markdown files in `.claude/agents/`:

```
.claude/
└── agents/
    ├── code-reviewer.md
    ├── security-auditor.md
    └── test-generator.md
```

### Frontmatter Format

```markdown
---
name: code-reviewer
description: Reviews code for bugs, style issues, and best practices. Use when asked to review code, audit changes, or check quality.
model: sonnet
color: blue
tools:
  - Read
  - Grep
  - Bash
permissions: auto
---

# Code Reviewer Agent

You are an expert code reviewer focused on finding bugs, style issues, and improvement opportunities.

## Your Task

When invoked, you will receive code to review. Your job is to:

1. Read and understand the code thoroughly
2. Identify bugs, security issues, and style problems
3. Suggest concrete improvements
4. Return a structured summary

## Review Checklist

- **Correctness**: Logic errors, edge cases, error handling
- **Security**: Input validation, injection risks, auth issues
- **Performance**: Inefficient algorithms, unnecessary operations
- **Style**: Naming, structure, documentation
- **Best Practices**: Language/framework conventions

## Output Format

Return findings as:

```
## Critical Issues
- [file:line] Description and fix

## Warnings
- [file:line] Description and suggestion

## Improvements
- [file:line] Description and recommendation
```

Keep findings concrete and actionable. Include line numbers.
```

### Frontmatter Fields

**Required:**
- `name` - Identifier (kebab-case, no spaces)
- `description` - When Claude should use this agent (keep concise!)

**Optional:**
- `model` - `opus`, `sonnet`, `haiku` (default: same as parent)
- `color` - UI color in IDE
- `tools` - Array of tool names (restricts available tools)
- `permissions` - `auto`, `manual`, `unsafe` (approval level)
- `run_in_background` - `true`/`false` (default: true)
- `context` - `fork` (inherits parent context), omit for fresh context

### Writing Good Descriptions

**Bad (too vague):**
```yaml
description: Reviews code
```

**Good (specific triggers):**
```yaml
description: Reviews code for bugs, style issues, and best practices. Use when asked to review code, audit changes, check pull requests, or assess code quality.
```

**Include:**
- What the agent does
- When to invoke it (specific scenarios)
- Keep under 200 characters if possible (counts toward context!)

## Invoking Subagents

### Via Agent Tool

```python
# In main conversation, Claude calls:
Agent(
    description="Review security in auth module",
    prompt="Review src/auth/ for security vulnerabilities. Focus on authentication, authorization, and input validation.",
    subagent_type="security-auditor",
    run_in_background=True
)
```

### Automatic Delegation

Claude automatically delegates when:
1. Task description matches subagent's description
2. Task scope matches subagent's expertise
3. Context isolation would benefit the workflow

**Example:**
- User: "Review the authentication code for security issues"
- Claude recognizes → matches `security-auditor` description → delegates automatically

## Delegation Patterns

### 1. Fan-Out / Fan-In (Parallel Analysis)

Multiple independent analyses that merge at the end.

```
Main Session
    ↓
    ├─→ Agent 1: Style Review
    ├─→ Agent 2: Security Review
    └─→ Agent 3: Performance Review
         ↓
    Merge Results
```

**When to use:** Independent analyses of same codebase
**Benefit:** 3 reviews in parallel = time of 1 review

### 2. Pipeline (Sequential Processing)

Each agent's output feeds the next.

```
Main → Agent 1 (Explore) → Agent 2 (Design) → Agent 3 (Implement)
```

**When to use:** Sequential dependencies
**Benefit:** Context isolation at each stage

### 3. Coordinator Pattern

Skill orchestrates subagents from main context.

```
Skill (Main Context - Cheap)
    ↓
    ├─→ Subagent A (Deep Analysis)
    ├─→ Subagent B (Deep Analysis)
    └─→ Subagent C (Deep Analysis)
         ↓
Skill synthesizes results
```

**When to use:** Complex multi-step workflows
**Benefit:** Skill stays in main context (cheap), delegates heavy work

**Example Structure:**
```markdown
---
skill: comprehensive-review
---

# Comprehensive Code Review

## Steps

1. Determine review dimensions (security, performance, style, tests)
2. Delegate each dimension to specialized subagent
3. Collect results
4. Synthesize and prioritize findings
5. Present unified report

## Implementation

[Invoke multiple subagents via Agent tool]
[Wait for results]
[Merge and deduplicate findings]
[Present to user]
```

## Best Practices

### Context Management

**Do:**
- Use subagents for tasks reading >10 files
- Keep subagent prompts focused and specific
- Return only relevant summaries, not full dumps
- Use `context: fork` when subagent needs parent context

**Don't:**
- Delegate simple 1-file edits
- Create subagent chains >3 deep
- Pass massive prompts to subagents
- Expect subagent to know main conversation details (unless forked)

### Tool Restrictions

Limit subagent tools to what they need:

```yaml
# Security reviewer doesn't need to edit
tools:
  - Read
  - Grep
  - web_search

# Test generator needs to edit and run
tools:
  - Read
  - Write
  - Edit
  - Bash
```

**Benefits:**
- Clearer purpose
- Safer permissions
- Faster loading

### Performance Tips

1. **Parallel when possible** - Independent tasks → parallel agents
2. **Reuse agents** - Same subagent for similar tasks
3. **Batch work** - Review all files in one agent call vs. multiple
4. **Background by default** - Let agents run while continuing work
5. **Description length** - Keep <200 chars (all descriptions load into context)

### Error Handling

**Subagent can:**
- Return partial results on errors
- Explain what failed
- Suggest alternatives

**Main session should:**
- Check subagent results before proceeding
- Have fallback for failed delegation
- Re-invoke with refined prompt if needed

## Common Subagent Examples

### Code Reviewer
```yaml
name: code-reviewer
description: Reviews code for bugs, style, and best practices
tools: [Read, Grep]
```

### Security Auditor
```yaml
name: security-auditor
description: Security-focused code review for vulnerabilities
tools: [Read, Grep, web_search]
```

### Test Generator
```yaml
name: test-generator
description: Generates unit and integration tests
tools: [Read, Write, Edit, Bash]
```

### Codebase Explorer
```yaml
name: explorer
description: Discovers code structure, dependencies, patterns
tools: [Read, Grep, Glob, Bash]
```

### Architecture Planner
```yaml
name: architect
description: Designs system architecture and technical plans
tools: [Read, Grep, web_search]
```

### Documentation Writer
```yaml
name: doc-writer
description: Writes technical documentation from code
tools: [Read, Write, Grep]
```

## Skills vs Subagents

### Use Skills When:
- Reusable instruction sets
- Lightweight guidance (loaded into main context)
- Orchestration logic
- Routing decisions

### Use Subagents When:
- Heavy computational work
- Context isolation needed
- Parallel execution desired
- Standardized autonomous workflows

### Best Pattern: Skill → Subagent

**Skill** (in main context):
- Decides what needs to be done
- Routes to appropriate subagents
- Lightweight orchestration

**Subagent** (isolated context):
- Does the heavy analysis
- Returns only findings
- Keeps main context clean

**Example:**
```
/review (skill) → determines review type
                → invokes security-auditor (subagent)
                → invokes performance-reviewer (subagent)
                → synthesizes results in main context
```

## Debugging Subagents

### Check if Subagent is Loaded

Subagents load from:
1. `.claude/agents/` (project-specific)
2. `~/.claude/agents/` (global)
3. Plugin directories
4. Built-in agents

### Common Issues

**Subagent not invoked:**
- Description doesn't match task
- Description too vague or too specific
- Name typo
- File not in correct directory

**Subagent fails:**
- Missing required tools
- Insufficient permissions
- Prompt unclear
- Syntax error in frontmatter

**Results incomplete:**
- Subagent context limit reached
- Task too broad
- Needs refinement in prompt

### Testing Subagents

1. Create minimal subagent
2. Explicitly invoke: "Use [agent-name] to..."
3. Check result format
4. Refine description and prompt
5. Test automatic delegation

## Token Economics

**Main context tokens are expensive:**
- Read 50 files = 50,000+ tokens in main context
- Subagent reads 50 files = 50,000 tokens in isolated context
- Subagent returns 500 token summary → saves 49,500 tokens

**Delegation overhead:**
- Subagent startup: ~200 tokens
- Subagent description in main context: ~50-200 tokens
- Break-even: tasks generating >1000 tokens of intermediate work

**Optimal strategy:**
- Small tasks: main context
- Large searches/reads: subagent
- Parallel work: multiple subagents (wall-time savings)

## Resources

- Claude Code Subagents Docs: https://code.claude.com/docs/en/sub-agents
- Agent Skills Standard: https://github.com/agent-skills/agent-skills
- Claude Code SDK: https://docs.anthropic.com/claude-code/sdk/subagents

## When to Guide Users

- User asks about code review, security audit, or other specialized analysis
- Task involves reading many files or generating large intermediate results
- Need for parallel execution is clear
- Creating reusable workflows for the project
- Optimizing context usage
- Troubleshooting why subagent wasn't invoked
- Explaining subagent vs skill tradeoffs
