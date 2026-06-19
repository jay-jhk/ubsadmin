# UBS Admin Portal
## Technical User Manual

**Document Version:** 1.0  
**Classification:** Internal – Technical Staff  
**Last Updated:** June 2026  
**Issued By:** Ministry of Finance — United Republic of Tanzania  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [System Architecture Overview](#2-system-architecture-overview)
3. [Accessing the UBS Admin Portal](#3-accessing-the-ubs-admin-portal)
   - 3.1 [UBS Login Page](#31-ubs-login-page)
   - 3.2 [Identity Portal Authentication](#32-identity-portal-authentication)
4. [Institution Dashboard](#4-institution-dashboard)
   - 4.1 [Dashboard Overview](#41-dashboard-overview)
   - 4.2 [Summary Metrics](#42-summary-metrics)
   - 4.3 [Manage Section](#43-manage-section)
   - 4.4 [Scope Hierarchy](#44-scope-hierarchy)
5. [Organisation Onboarding](#5-organisation-onboarding)
6. [User Management](#6-user-management)
7. [Service Providers (SPs)](#7-service-providers-sps)
8. [Theme Editor](#8-theme-editor)
9. [Settings](#9-settings)
10. [Appendix](#10-appendix)

---

## 1. Introduction

### 1.1 Purpose

This document serves as a comprehensive technical reference for personnel responsible for administering the **UBS Admin Portal** — the administrative interface of the **Universal Billing System (UBS)** of the United Republic of Tanzania.

It covers system access, organisation onboarding, environment setup, user management, service provider configuration, and workflow management.

This manual is intended for:

| Audience | Responsibilities |
|---|---|
| **UBS Administrators** | Onboarding organisations and provisioning institutional environments |
| **Institution Administrators** | Managing users, roles, service providers, and operations within their provisioned environment |
| **Technical Support Staff** | Troubleshooting, platform maintenance, and system configuration |

### 1.2 Scope

This manual covers the end-to-end administrative lifecycle of the UBS Admin Portal — from initial system access and authentication, through organisation onboarding, to day-to-day institutional operations.

### 1.3 System Description

The **Universal Billing System (UBS)** is a unified government platform that enables institutions to:

- **Automate Government Workflows** — Capture and digitise institutional business processes using BPMN workflows and decision engines
- **GePG Integration** — Perform seamless billing, payment processing, and receipt generation via the Government e-Payment Gateway (GePG)
- **Multi-Institution Support** — Serve multiple institutions, service providers, and collection centres from a single unified platform

### 1.4 Related Systems

| System | Role |
|---|---|
| **Identity Portal** | Central identity provider (Ministry of Finance) for all user creation and authentication |
| **UBS Admin Portal** | Organisation onboarding and institutional environment provisioning |
| **Institution Environment** | Operational workspace used by institution administrators post-onboarding |
| **GePG** | Government e-Payment Gateway for billing and payment collection |

---

## 2. System Architecture Overview

The UBS Admin Portal operates within a two-tier administrative model, with centralised identity management provided by the Identity Portal.

```
┌──────────────────────────────────────────────┐
│              Identity Portal                 │
│   Ministry of Finance — United Republic      │
│   of Tanzania                                │
│   (User Creation & SSO Authentication)       │
└─────────────────────┬────────────────────────┘
                      │  SSO Redirect
                      ▼
┌──────────────────────────────────────────────┐
│           UBS Admin Portal                   │
│   Universal Billing System                   │
│   (Organisation Onboarding &                 │
│    Environment Provisioning)                 │
└─────────────────────┬────────────────────────┘
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
   ┌─────────┐  ┌──────────┐  ┌──────────────┐
   │Institution│  │ Service  │  │  Collection  │
   │Dashboard │  │Providers │  │   Centres    │
   └─────────┘  └──────────┘  └──────────────┘
```

**Key Principle:** All user identities are centrally managed on the Identity Portal (Ministry of Finance). The UBS Admin Portal authenticates users via Single Sign-On (SSO) and does not manage credentials directly.

---

## 3. Accessing the UBS Admin Portal

### 3.1 UBS Login Page

**URL:** `http://<server-address>:8080/login`

Upon navigating to the portal URL, users are presented with the UBS landing page.

**Screen Layout:**

| Panel | Description |
|---|---|
| **Left Panel** | System overview — highlights Workflow Automation, GePG Integration, and Multi-Institution capabilities |
| **Right Panel** | Sign-in panel displaying the Tanzania coat of arms, system name (UBS — Universal Billing System), and the authentication button |

**To initiate login:**

1. Navigate to the UBS Admin Portal URL in a supported web browser
2. On the right panel, click **"Continue with Identity Portal"**
3. The system redirects to the Identity Portal for authentication

> **Security Note:** The portal uses **256-bit TLS encryption** and **government-grade security**. All authentication is handled exclusively by the Identity Portal — no credentials are entered on the UBS login page itself.

---

### 3.2 Identity Portal Authentication

Upon clicking "Continue with Identity Portal", the user is redirected to the **Identity Portal** — the central Single Sign-On (SSO) service operated by the Ministry of Finance.

**Identity Portal URL format:** `http://<identity-server>:8081/login?sso_session=<session-token>`

**Authentication Steps:**

| Step | Action |
|---|---|
| **1** | Enter your government-issued **Username** (e.g., `firstname.lastname`) |
| **2** | Enter your **Password** |
| **3** | Click **"SIGN IN"** |
| **4** | Upon successful authentication, the system redirects back to the UBS Admin Portal |

**Password Recovery:**

If a user has forgotten their password, click **"Forgot your password?"** on the Identity Portal login page. Password reset requests are managed by the Identity Portal administrator.

> **Important:** User accounts are created and managed exclusively on the Identity Portal by authorised administrators. Users cannot self-register. Contact the Identity Portal administrator to create new accounts or reset credentials.

**Common Authentication Issues:**

| Issue | Probable Cause | Resolution |
|---|---|---|
| Invalid credentials error | Incorrect username or password | Verify username format; use "Forgot your password?" if needed |
| Account not found | Account not created on Identity Portal | Contact Identity Portal administrator |
| Redirect failure | Network or session timeout | Clear browser cache and retry |
| Access denied after login | Insufficient role assigned | Contact UBS Administrator to verify role assignment |

---

## 4. Institution Dashboard

### 4.1 Dashboard Overview

Upon successful login, the institution administrator is presented with the **Institution Dashboard** — the central management interface for their provisioned organisation.

**Navigation:**

- **Left Sidebar** — Primary navigation menu containing: Dashboard, User Management, Theme Editor, Service Providers, Settings
- **Top Bar** — Displays the active institution name (e.g., *Ministry of Agriculture*) and the logged-in user's initials
- **Breadcrumb** — `Home > Dashboard` — indicates current location within the portal

**Dashboard Header:**

The coloured banner at the top of the dashboard displays the institution's key information:

| Field | Description |
|---|---|
| **Institution Name** | Full name of the institution (e.g., *Ministry of Agriculture*) |
| **Code** | Short institution code (e.g., `ASA`) |
| **Vote Number** | Government vote number (e.g., `Vote: 100`) |
| **Status** | Current activation status (`ACTIVE` / `INACTIVE`) |
| **Address** | Registered physical address of the institution |

---

### 4.2 Summary Metrics

The dashboard displays four summary metric cards providing a real-time overview of the institution's environment:

| Metric | Description |
|---|---|
| **USERS** | Total number of users created within this institution's environment |
| **ROLES** | Total number of roles configured for this institution |
| **SPS** | Total number of Service Providers registered under this institution |
| **CCS** | Total number of Collection Centres registered under this institution |

---

### 4.3 Manage Section

The **Manage** section provides quick-access shortcuts to institution-level features:

| Module | Description |
|---|---|
| **Service Providers** | Manage Service Providers (SPs) registered under this institution. Displays the current SP count. |
| **User Management** | Manage users, roles, and permissions for this institution |
| **Theme Editor** | Customise the visual look and feel of the institution's portal |
| **Exchange Rates** | Read-only view of exchange rates configured across the institution's Service Providers |

---

### 4.4 Scope Hierarchy

The **Scope Hierarchy** table at the bottom of the dashboard provides a structured overview of the institution's entire service delivery hierarchy:

**Summary Line:** Displays aggregate counts — e.g., *"2 Service Providers · 1 Sub-SP · 2 Collection Centres"*

**Table Columns:**

| Column | Description |
|---|---|
| **Service Provider** | Name and code of each registered Service Provider |
| **Status** | Current status of the SP (`ACTIVE` / `INACTIVE`) |
| **Sub-SPs** | Number of Sub-Service Providers under each SP |
| **Collection Centres** | Number of Collection Centres under each SP |
| **Created** | Date the SP was registered |

**Example Scope Hierarchy:**

| Service Provider | Status | Sub-SPs | Collection Centres | Created |
|---|---|---|---|---|
| TOSCI (SP99321) | ACTIVE | 0 | 0 | May 18, 2026 |
| ASA (SP19940) | ACTIVE | 1 | 2 | May 21, 2026 |

> **Note:** The Scope Hierarchy is a read-only overview on the dashboard. To manage individual Service Providers, navigate to **Service Providers** via the sidebar or the Manage section.

---

## 5. Organisation Onboarding

### 5.1 Overview

Organisation onboarding is performed exclusively by the **UBS Administrator**. This process provisions a dedicated environment for an institution, which the institution administrator subsequently uses to manage their operations.

### 5.2 Onboarding Prerequisites

Before initiating onboarding, ensure the following are in place:

| Prerequisite | Responsible Party |
|---|---|
| Institution administrator account exists on the Identity Portal | Identity Portal Administrator |
| Organisation details are verified and approved | UBS Administrator |
| Required roles have been assigned on the Identity Portal | Identity Portal Administrator |

### 5.3 Onboarding Steps

> *(Detailed step-by-step screens to be documented as additional screenshots are provided)*

**High-Level Process:**

1. Log in to the UBS Admin Portal using Identity Portal credentials
2. Navigate to the Organisation Onboarding module
3. Create a new Organisation — enter organisation details and configuration parameters
4. Assign the institution administrator — link the pre-created Identity Portal account to the organisation
5. Provision the environment — the system generates the institution's dedicated workspace
6. Verify the setup — confirm the institution administrator can access their environment

### 5.4 Post-Onboarding Handover

Once onboarding is complete, the institution administrator gains access to their provisioned environment and can begin:

- Creating and managing users within their organisation
- Configuring Service Providers and Collection Centres
- Setting up workflows
- Managing day-to-day operations

---

## 6. User Management

> *(To be completed — awaiting screenshots)*

---

## 7. Service Providers (SPs)

> *(To be completed — awaiting screenshots)*

---

## 8. Theme Editor

> *(To be completed — awaiting screenshots)*

---

## 9. Settings

> *(To be completed — awaiting screenshots)*

---

## 10. Appendix

### 10.1 Glossary

| Term | Definition |
|---|---|
| **UBS** | Universal Billing System — the unified government billing and workflow platform |
| **UBS Administrator** | Top-level administrator responsible for organisation onboarding on the UBS Admin Portal |
| **Institution Administrator** | Administrator assigned to manage a specific organisation's environment |
| **Identity Portal** | The central identity and SSO authentication platform operated by the Ministry of Finance |
| **SSO** | Single Sign-On — authentication mechanism that allows one set of credentials to access multiple systems |
| **GePG** | Government e-Payment Gateway — the government's payment processing infrastructure |
| **SP** | Service Provider — a service delivery entity registered under an institution |
| **Sub-SP** | Sub-Service Provider — a secondary service provider nested under a parent SP |
| **CC / CCS** | Collection Centre(s) — physical or logical points for payment or service collection |
| **Vote Number** | A government budget classification number assigned to each institution |
| **BPMN** | Business Process Model and Notation — standard for workflow automation |
| **Organisation Onboarding** | The process of provisioning a new institutional environment on the UBS Admin Portal |

### 10.2 Document Control

| Version | Date | Author | Notes |
|---|---|---|---|
| 1.0 | June 2026 | UBS Technical Team | Initial draft — Login flow and Dashboard documented |

---

*This document is confidential and intended for authorised technical personnel only.*  
*© 2026 Ministry of Finance — United Republic of Tanzania*
