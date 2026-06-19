# UBS Admin Portal
## Technical User Manual

**Document Version:** 1.0  
**Classification:** Internal – Technical Staff  
**Last Updated:** June 2026  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [System Architecture Overview](#2-system-architecture-overview)
3. [Identity & Authentication — MoFP Identity Portal](#3-identity--authentication--mofp-identity-portal)
4. [Organisation Onboarding](#4-organisation-onboarding)
5. [Institution Administration](#5-institution-administration)
6. [User Management](#6-user-management)
7. [Workflow Configuration](#7-workflow-configuration)
8. [Appendix](#8-appendix)

---

## 1. Introduction

### 1.1 Purpose

This document serves as a comprehensive technical reference for personnel responsible for administering the **UBS Admin Portal**. It covers system access, organisation onboarding, environment setup, user management, and workflow configuration.

This manual is intended for:

- **UBS Administrators** — responsible for onboarding organisations and provisioning institutional environments
- **Institution Administrators** — responsible for managing users, workflows, and operations within their provisioned environment
- **Technical Support Staff** — responsible for troubleshooting and platform maintenance

### 1.2 Scope

This manual covers the end-to-end administrative lifecycle of the UBS Admin Portal, from initial organisation onboarding through to day-to-day institutional operations.

### 1.3 Related Systems

| System | Role |
|---|---|
| **MoFP Identity Portal** | Central identity provider for all user creation and authentication |
| **UBS Admin Portal** | Organisation onboarding and environment provisioning |
| **Institution Portal** | Operational environment used by institution administrators post-onboarding |

---

## 2. System Architecture Overview

The UBS Admin Portal operates within a two-tier administrative model:

```
┌─────────────────────────────────────┐
│         MoFP Identity Portal        │
│   (User Creation & Authentication)  │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│          UBS Admin Portal           │
│   (Organisation Onboarding &        │
│    Environment Provisioning)        │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│       Institution Environment       │
│  (User Mgmt, Workflows, Operations) │
└─────────────────────────────────────┘
```

**Key Principle:** All user identities are centrally managed on the MoFP Identity Portal. The UBS Admin Portal does not create users directly — it provisions the organisational environments that institution administrators operate within.

---

## 3. Identity & Authentication — MoFP Identity Portal

### 3.1 Overview

All system users — including UBS administrators and institution administrators — are **created and authenticated exclusively through the MoFP Identity Portal**. No user accounts are created directly within the UBS Admin Portal.

### 3.2 User Provisioning Process

Before any user can access the UBS Admin Portal or an institution's environment, the following must be completed on the MoFP Identity Portal:

1. User account is created on the MoFP Identity Portal
2. Appropriate roles and permissions are assigned to the user
3. User credentials are issued and authentication is configured
4. The user account becomes available for assignment within the UBS Admin Portal

### 3.3 Authentication Flow

```
User → MoFP Identity Portal (Login) → Token Issued → UBS Admin Portal Access Granted
```

> **Note for Technical Staff:** Any access issues should first be investigated at the MoFP Identity Portal level before escalating to UBS Admin Portal configuration.

---

## 4. Organisation Onboarding

### 4.1 Overview

Organisation onboarding is performed exclusively by the **UBS Administrator**. This process provisions a dedicated environment for an institution, which the institution's administrator will subsequently use to manage their own operations.

### 4.2 Onboarding Prerequisites

Before initiating onboarding, ensure the following are in place:

| Prerequisite | Responsible Party |
|---|---|
| Institution's administrator account exists on MoFP Identity Portal | MoFP Administrator |
| Organisation details are verified and approved | UBS Administrator |
| Required roles have been assigned on MoFP Identity Portal | MoFP Administrator |

### 4.3 Onboarding Steps

> *(Screenshots and detailed step-by-step instructions to be added in subsequent sections)*

**High-Level Process:**

1. **Log in** to the UBS Admin Portal using MoFP Identity Portal credentials
2. **Navigate** to the Organisation Onboarding module
3. **Create a new Organisation** — enter organisation details and configuration parameters
4. **Assign the Institution Administrator** — link the pre-created MoFP account to the organisation
5. **Provision the Environment** — the system generates the institution's dedicated workspace
6. **Verify the setup** — confirm the institution administrator can access their environment

### 4.4 Post-Onboarding Handover

Once onboarding is complete, the institution administrator gains access to their provisioned environment and can begin:

- Creating and managing users within their organisation
- Configuring workflows
- Managing day-to-day operations

---

## 5. Institution Administration

### 5.1 Overview

The institution administrator operates within the environment provisioned by the UBS Administrator. Their responsibilities include user management, workflow setup, and operational configuration.

> *(Detailed institution administration procedures to be documented in subsequent sections based on provided screenshots)*

---

## 6. User Management

> *(To be completed — awaiting screenshots and additional details)*

---

## 7. Workflow Configuration

> *(To be completed — awaiting screenshots and additional details)*

---

## 8. Appendix

### 8.1 Glossary

| Term | Definition |
|---|---|
| **UBS Administrator** | Top-level administrator responsible for organisation onboarding on the UBS Admin Portal |
| **Institution Administrator** | Administrator assigned to manage a specific organisation's environment |
| **MoFP Identity Portal** | The central identity and authentication platform for all system users |
| **Organisation Onboarding** | The process of provisioning a new institutional environment on the UBS Admin Portal |
| **Environment** | The dedicated workspace provisioned for an institution post-onboarding |

### 8.2 Document Control

| Version | Date | Author | Notes |
|---|---|---|---|
| 1.0 | June 2026 | UBS Technical Team | Initial draft |

---

*This document is confidential and intended for authorised technical personnel only.*
