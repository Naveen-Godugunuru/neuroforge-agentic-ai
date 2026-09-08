# NeuroForge – AI-Powered Production Incident Response
NeuroForge is a multi-agent AI system built using **Neuro-SAN Studio** to automate production incident investigation, root cause analysis, remediation recommendation, and ServiceNow incident updates.
The solution brings together specialized AI agents that collaborate to analyze a production incident from detection to resolution.
---
## Problem Statement
Production support teams spend significant time manually investigating incidents across multiple systems.
A typical incident investigation requires engineers to:
- Review ServiceNow incident details
- Determine incident priority and business impact
- Search and analyze Splunk logs
- Correlate application errors with infrastructure metrics
- Identify the probable root cause
- Decide appropriate remediation
- Validate whether the issue is resolved
- Update the ServiceNow incident
This process can be time-consuming, especially during critical P1 production incidents.
---
## Our Solution

I created a multi-agent AI production incident response system. When a ServiceNow incident arrives, the Incident Commander determines its severity and coordinates specialized agents. The Splunk Investigator correlates production telemetry, the RCA Agent identifies the root cause with an evidence-based confidence score, and the Resolution Agent recommends a safe remediation. For critical P1 incidents, the system introduces a human approval gate before any production-changing action

NeuroForge uses a multi-agent architecture where each agent has a specialized responsibility.
The agents collaborate to transform a ServiceNow incident into an evidence-based RCA and safe remediation recommendation.

                     ServiceNow Incident
                              |
                              v
                     Incident Commander
                     Priority & Impact
                              |
                              v
                   Splunk Investigator
                  Logs & Error Evidence
                             |
                             v
                        RCA Agent
                 Root Cause + Confidence
                             |
                             v
                     Resolution Agent
                  Remediation & Validation
                             |
                             v
                      Human Approval
                     For Risky Actions
                             |
                             v
                    ServiceNow Incident
                          Update



## Multi-Agent Architecture

### 1. Incident Commander

The Incident Commander acts as the orchestration agent.

### Responsibilities:

    -Retrieve the ServiceNow incident
    -Determine priority from P1 to P5
    -Explain the reason for the priority
    -Identify the affected service
    -Identify business impact
    -Coordinate Splunk investigation
    -Pass investigation findings to the RCA Agent
    -Pass RCA findings to the Resolution Agent
    -Produce the final incident response summary

### Priority Classification

## Priority                                 Description

    P1              Critical production outage or major customer/business impact
    P2              High impact but service is partially available
    P3              Medium impact with workaround available
    P4              Low impact or minor issue
    P5              Informational or very low impact

## 2. Splunk Investigator

The Splunk Investigator analyzes production log evidence.

### Responsibilities:

    -Investigate application logs
    -Identify error patterns
    -Analyze error rates
    -Identify affected components
    -Correlate application errors with infrastructure metrics
    -Provide evidence supporting the suspected root cause

The prototype currently uses mock Splunk data to demonstrate the investigation workflow.

## 3. RCA Agent

The RCA Agent performs evidence-based Root Cause Analysis.

### Responsibilities:
    
    -Identify the most probable root cause
    -Correlate ServiceNow and Splunk evidence
    -Identify contributing factors
    -Determine business impact
    -Generate an RCA confidence score from 0–100%
    -Clearly distinguish confirmed evidence from assumptions

The confidence score is based on the strength and consistency of the available evidence.

## 4. Resolution Agent

The Resolution Agent acts as a production resolution advisor.

### Responsibilities:

    -Recommend immediate remediation
    -Determine whether human approval is required
    -Provide validation steps
    -Recommend long-term preventive fixes
    -Prepare the ServiceNow incident update

### The system separates:
    RECOMMENDED ACTION
    HUMAN APPROVAL REQUIRED
    EXECUTED ACTION

This prevents the AI from incorrectly claiming that a production change was executed.

## Human-in-the-Loop Safety

Production-changing actions require human approval.

For P1 incidents, the AI can analyze the situation and recommend a remediation, but it should not independently execute risky production changes without approval.

                AI Investigation
                    |
                    v
                AI Recommendation
                    |
                    v
                Human Approval
                    |
                    v
                Production Action
                    |
                    v
                Validation

This provides a safer approach for AI-assisted production operations.

## Demo Scenario

    Incident: INC0012345
    Service: Payment API
    Environment: Production
    Priority: P1 – Critical
    Issue: Payment API returning HTTP 500 errors.

## ServiceNow Incident Information

The incident indicates that customers are experiencing payment failures and are unable to complete payments.
The incident has:
                    Impact: High
                    Urgency: High
                    Priority: P1
                    State: In Progress
                    Assignment Group: Production Support

## Splunk Investigation

The Splunk Investigator identifies the following evidence.

### Error Evidence

    -HTTP 500 - Payment request failed
    -HikariPool-1 - Connection is not available
    -Database connection timeout

## Metrics

### Metric                  Value

HTTP 500 Errors         1842
Error Rate              78%
DB Connection Pool      100% utilized
Average Latency         8.7 second

## Correlation

HTTP 500 errors increased at the same time that database connection pool utilization reached 100%.

This correlation provides strong evidence for the RCA.

## Root Cause Analysis

### Probable Root Cause

Database connection pool exhaustion causing Payment API requests to fail.

Supporting Evidence
    -HTTP 500 errors increased significantly
    -Database connection timeout errors were detected
    -Hikari connection pool reported unavailable connections
    -Database connection pool utilization reached 100%
    -Application errors and database pool exhaustion occurred in the same time window

### RCA Confidence : 94%

The confidence score is high because multiple independent pieces of log and metric evidence point toward the same failure mechanism.

## Recommended Resolution

### Immediate Action
Safely restore the Payment API by addressing the database connection pool exhaustion.

### Potential actions include:
    -Restart affected application pods if appropriate
    -Review current database connection pool configuration
    -Increase connection pool capacity after validating database capacity

## Human Approval

Required for production-changing actions.

The AI provides the recommendation but does not claim execution without actual execution evidence.

Validation

### After remediation:
    -Monitor HTTP 500 error rate
    -Monitor Payment API latency
    -Check database connection pool utilization
    -Verify successful payment transactions
    -Confirm that database timeout errors have stopped

### Long-Term Fix

    -Review database connection pool sizing
    -Add connection pool monitoring and alerting
    -Improve application connection handling
    -Establish capacity thresholds
    -Add automated detection for connection pool exhaustion

## ServiceNow Update

The Resolution Agent prepares a ServiceNow work-note update containing:
        -Investigation findings
        -Root cause
        -RCA confidence
        -Recommended remediation
        -Validation plan
        -Current incident status

The prototype includes a mock ServiceNow update tool to demonstrate this workflow.

## Technology Stack

    -Neuro-SAN Studio – Multi-agent orchestration
    -Python – Custom coded tools
    -HOCON – Agent and network configuration
    -Gemini – Large Language Model
    -ServiceNow – Incident management
    -Splunk – Production log investigation
    -Git / GitHub – Source control

## Project Structure
```text
neuroforge/
│
├── coded_tools/
│   └── prod_incident_response/
│       ├── __init__.py
│       ├── incident_tools.py
│       └── splunk_tools.py
│
├── config/
│   ├── llm_config.hocon
│   └── plugins.hocon
│
├── registries/
│   ├── manifest.hocon
│   ├── prod_incident_response.hocon
│   └── generated/
│
├── src/
│   └── neuroforge/
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```
## Coded Tools

The prototype implements custom coded tools for:

## ServiceNow Incident Tool

Retrieves mock incident information such as:
        --Incident ID
        --Service
        --Environment
        --Description
        --Impact
        --Urgency
        --Priority
        --Business impact
        --Assignment group

## Splunk Investigator Tool

Returns mock production evidence including:
        --Log errors
        --Error metrics
        --Connection pool utilization
        --Latency
        --Affected components
        --Correlation
        --Suspected root cause
        --Evidence confidence

## ServiceNow Update Tool

Demonstrates updating the incident with:
        --Investigation findings
        --RCA
        --Remediation recommendation
        --Work notes
        --Current status

## Running the Project

1. Create the virtual environment :uv venv
2. Activate the environment: .venv\Scripts\activate
3. Install dependencies: uv sync
4. Configure the LLM API key : Create a local .env file and configure your Gemini API key.
            --GOOGLE_API_KEY=YOUR_API_KEY
Never commit .env or any API key to GitHub.
5. Start Neuro-SAN Studio: ns run
Open the Neuro-SAN Studio UI and select: prod_incident_response

### Demo Prompt : Use the following prompt in the Neuro-SAN Studio chat:

### Analyze ServiceNow incident INC0012345

The expected workflow is:

ServiceNow Incident
       ↓
Incident Commander
       ↓
Splunk Investigation
       ↓
RCA Analysis
       ↓
Resolution Recommendation
       ↓
Human Approval
       ↓
ServiceNow Update

## Expected Demo Output:  The system should identify:
        --Incident ID: INC0012345
        --Priority: P1
        --Affected Service: Payment API
        --Business Impact: Customers are unable to complete payments.
        -- Root Cause: Database connection pool exhaustion.
        --RCA Confidence: 94%
        --Immediate Action: Recommend safe remediation after human approval.

### Validation:
        --Monitor HTTP 500 errors, latency,
        --database connection pool utilization,
        --and successful payment transactions.

## Current Prototype Scope

This hackathon prototype uses mock ServiceNow and Splunk data to demonstrate the complete agentic workflow safely.

No real production infrastructure is modified by the prototype.

This allows the architecture and decision-making workflow to be demonstrated without creating production risk.

## Future Enhancements : The prototype can be extended with real enterprise integrations.

## ServiceNow
        --ServiceNow REST API integration
        --Real incident retrieval
        --Real incident updates
        --Automated work notes

## Splunk
        --Splunk REST API integration
        --Real-time log searches
        --Real-time metric correlation
        --Historical incident analysis

## Remediation
        --Automated remediation tools
        --Approval workflow integration
        --Safe rollback mechanisms
        --Post-remediation validation

## Intelligence
        --Automatic incident correlation
        --Incident trend analysis
        --Predictive incident detection
        --Knowledge-base integration
        --Similar-incident discovery
        --Automated post-incident reporting

## Safety Principles
        --NeuroForge follows these principles:
        --Evidence before conclusion
        --No invented incident or log data
        --Clear RCA confidence scoring
        --Human approval for risky production changes
        --No false claims of execution
        --Prefer safe and reversible remediation
        --Clear separation between recommendation and execution

## Hackathon Value

NeuroForge demonstrates how agentic AI can assist production support engineers by reducing manual investigation effort while maintaining human control over critical production actions.

## The solution combines:

Incident Management  + Observability  + AI Investigation + Root Cause Analysis + Safe Remediation + Human-in-the-Loop

into a single multi-agent production support workflow

## Project: NeuroForge – AI-Powered Production Incident Response

### Built using Neuro-SAN Studio for the AI Hackathon.
