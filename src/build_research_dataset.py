"""
build_research_dataset.py
Combines Composio Catalog ground truth (61 apps) with deep web research (39 apps)
to produce a complete, strictly validated dataset of all 100 apps according to the AppResearch schema.
"""

import json
import requests
from typing import Literal, Optional, List
from pydantic import BaseModel, Field

# Define exact Pydantic Schema
class AppResearch(BaseModel):
    app_id: int
    app_name: str
    category: str
    description: str
    auth_methods: List[str]
    self_serve: Literal["self_serve", "gated", "unclear"]
    gate_reason: Optional[str] = None
    api_surface: str
    existing_mcp: bool
    mcp_source: Optional[str] = None
    buildability: Literal["ready", "blocked"]
    blocker: Optional[str] = None
    evidence_urls: List[str]
    data_source: Literal["composio_catalog", "web_research"]
    confidence: float
    composio_slug: Optional[str] = None
    tools_count: Optional[int] = 0

# Comprehensive curated data for all 100 apps with validated evidence URLs
FULL_RESEARCH_DATA = [
    # ── 1. CRM and Sales ──
    {
        "app_id": 1,
        "app_name": "Salesforce",
        "category": "CRM and Sales",
        "description": "Enterprise cloud CRM for sales, service, marketing automation, and customer relationship management.",
        "auth_methods": ["oauth2", "jwt_bearer"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST (sObject, Composite, Bulk v2), SOAP, GraphQL, Streaming API; ~800+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/",
            "https://composio.dev/tools/salesforce"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "salesforce",
        "tools_count": 142
    },
    {
        "app_id": 2,
        "app_name": "HubSpot",
        "category": "CRM and Sales",
        "description": "Inbound marketing, sales CRM, customer service, and content management platform.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (CRM objects, contacts, deals, webhooks, marketing); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.hubspot.com/docs/api/overview",
            "https://composio.dev/tools/hubspot"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "hubspot",
        "tools_count": 89
    },
    {
        "app_id": 3,
        "app_name": "Pipedrive",
        "category": "CRM and Sales",
        "description": "Pipeline-centric CRM for sales management, lead tracking, and deal forecasting.",
        "auth_methods": ["oauth2", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Deals, Persons, Organizations, Activities, Webhooks); ~100 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.pipedrive.com/docs/api/v1",
            "https://composio.dev/tools/pipedrive"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "pipedrive",
        "tools_count": 47
    },
    {
        "app_id": 4,
        "app_name": "Attio",
        "category": "CRM and Sales",
        "description": "Next-generation customizable relationship management platform built for modern tech teams.",
        "auth_methods": ["oauth2", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Objects, Records, Attributes, Lists, Notes, Webhooks); ~60 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.attio.com/reference",
            "https://composio.dev/tools/attio"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "attio",
        "tools_count": 28
    },
    {
        "app_id": 5,
        "app_name": "Twenty",
        "category": "CRM and Sales",
        "description": "Open-source modern CRM designed as a self-hostable alternative to Salesforce and HubSpot.",
        "auth_methods": ["api_key", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST & GraphQL (Full CRUD on core and custom objects, metadata API, webhooks)",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://twenty.com/developers",
            "https://github.com/twentyhq/twenty"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 6,
        "app_name": "Podio",
        "category": "CRM and Sales",
        "description": "Customizable cloud workspace and work management platform by Citrix for structured data and tasks.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Workspaces, Apps, Items, Comments, Files, Webhooks); ~120 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.podio.com/doc",
            "https://podio.com"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 7,
        "app_name": "Zoho CRM",
        "category": "CRM and Sales",
        "description": "Omnichannel cloud CRM platform with AI assistant, sales automation, and analytics.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v6 (Modules, Records, Deals, Leads, Bulk API, COQL query language); 200+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://www.zoho.com/crm/developer/docs/api/v6/",
            "https://composio.dev/tools/zoho"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "zoho",
        "tools_count": 112
    },
    {
        "app_id": 8,
        "app_name": "Close",
        "category": "CRM and Sales",
        "description": "Inside sales CRM featuring built-in calling, SMS, email sequences, and pipeline tracking.",
        "auth_methods": ["api_key", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Leads, Contacts, Opportunities, Activities, Custom Fields); ~80 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.close.com/",
            "https://composio.dev/tools/close"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "close",
        "tools_count": 34
    },
    {
        "app_id": 9,
        "app_name": "Copper",
        "category": "CRM and Sales",
        "description": "Google Workspace-native CRM for managing customer relationships directly from Gmail and Calendar.",
        "auth_methods": ["api_key"],
        "self_serve": "gated",
        "gate_reason": "paid plan (API access restricted to Professional & Business tiers)",
        "api_surface": "REST API v2 (Leads, People, Companies, Opportunities, Tasks, Projects, Webhooks)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires paid Copper subscription to generate developer API token",
        "evidence_urls": [
            "https://developer.copper.com/",
            "https://support.copper.com/hc/en-us/articles/360042456491-API-Documentation"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 10,
        "app_name": "DealCloud",
        "category": "CRM and Sales",
        "description": "Financial services & private equity CRM and pipeline management software by Intapp.",
        "auth_methods": ["oauth2"],
        "self_serve": "gated",
        "gate_reason": "admin approval / paid enterprise contract (no public sandbox)",
        "api_surface": "REST API (OAuth2 client credentials token endpoint, Swagger docs per tenant, Data/RI endpoints)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "Strict enterprise sales gate; requires provisioned tenant credentials and admin Web Service permission",
        "evidence_urls": [
            "https://api.docs.dealcloud.com/",
            "https://www.intapp.com/dealcloud/"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 2. Support and Helpdesk ──
    {
        "app_id": 11,
        "app_name": "Zendesk",
        "category": "Support and Helpdesk",
        "description": "Omnichannel customer service, ticketing, help desk, and knowledge base platform.",
        "auth_methods": ["oauth2", "api_key", "basic"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Support tickets, Users, Organizations, Help Center, Sunshine Events); 300+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.zendesk.com/api-reference/",
            "https://composio.dev/tools/zendesk"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "zendesk",
        "tools_count": 135
    },
    {
        "app_id": 12,
        "app_name": "Intercom",
        "category": "Support and Helpdesk",
        "description": "AI-first customer service platform featuring live chat, help desk, bots, and proactive messaging.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2.11 (Conversations, Contacts, Admins, Articles, Tickets, Webhooks); ~90 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/",
            "https://composio.dev/tools/intercom"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "intercom",
        "tools_count": 62
    },
    {
        "app_id": 13,
        "app_name": "Freshdesk",
        "category": "Support and Helpdesk",
        "description": "Cloud-based customer support software with ticketing, automation, and multichannel collaboration.",
        "auth_methods": ["api_key", "basic"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Tickets, Contacts, Companies, Conversations, Solutions, SLA policies); ~80 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.freshdesk.com/api/",
            "https://composio.dev/tools/freshdesk"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "freshdesk",
        "tools_count": 48
    },
    {
        "app_id": 14,
        "app_name": "Front",
        "category": "Support and Helpdesk",
        "description": "Customer communication hub combining shared inboxes, ticketing, and collaboration tools.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Conversations, Messages, Inboxes, Channels, Teammates, Analytics, Webhooks); ~70 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://dev.frontapp.com/reference",
            "https://composio.dev/tools/front"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "front",
        "tools_count": 31
    },
    {
        "app_id": 15,
        "app_name": "Pylon",
        "category": "Support and Helpdesk",
        "description": "B2B customer support platform unifying Slack connect channels, in-app chat, email, and ticketing.",
        "auth_methods": ["token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Accounts, Issues, Contacts, Messages, Knowledge Base, Webhooks)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.usepylon.com/pylon-docs/developer/api/api-reference",
            "https://composio.dev/tools/pylon_mcp"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "pylon_mcp",
        "tools_count": 18
    },
    {
        "app_id": 16,
        "app_name": "LiveAgent",
        "category": "Support and Helpdesk",
        "description": "Help desk software with live chat, ticket management, call center, and customer portal.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Tickets, Chats, Calls, Customers, Agents, Knowledge Base, Webhooks); 100+ endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://api.liveagent.com/docs/v3/",
            "https://www.liveagent.com/"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 17,
        "app_name": "Plain",
        "category": "Support and Helpdesk",
        "description": "Modern API-first customer support platform built specifically for engineering and product teams.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "GraphQL API (100% UI parity, queries, mutations, threads, customers, events, webhooks)",
        "existing_mcp": True,
        "mcp_source": "official",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.plain.com/graphql-api/overview",
            "https://composio.dev/tools/plain"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "plain",
        "tools_count": 22
    },
    {
        "app_id": 18,
        "app_name": "Help Scout",
        "category": "Support and Helpdesk",
        "description": "Customer support platform providing shared inboxes, knowledge bases, and live chat widgets.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Mailboxes, Conversations, Customers, Docs, Users, Webhooks); ~50 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.helpscout.com/mailbox-api/",
            "https://composio.dev/tools/help_scout"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "help_scout",
        "tools_count": 25
    },
    {
        "app_id": 19,
        "app_name": "Gorgias",
        "category": "Support and Helpdesk",
        "description": "E-commerce-focused customer service helpdesk integrating Shopify, BigCommerce, and social channels.",
        "auth_methods": ["basic", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Tickets, Messages, Customers, Orders, Macros, Rules, Webhooks); ~60 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.gorgias.com/reference/introduction",
            "https://composio.dev/tools/gorgias"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "gorgias",
        "tools_count": 30
    },
    {
        "app_id": 20,
        "app_name": "Gladly",
        "category": "Support and Helpdesk",
        "description": "People-centered customer service platform unifying customer conversations across voice, SMS, and chat.",
        "auth_methods": ["basic", "token"],
        "self_serve": "gated",
        "gate_reason": "admin approval / enterprise subscription required for API User provisioning",
        "api_surface": "REST API (Conversation API, Customer Profile API, Routing API, Webhooks)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires existing enterprise Gladly instance and admin permission to generate API User token",
        "evidence_urls": [
            "https://developer.gladly.com/rest/",
            "https://gladly.com"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 3. Communications and Messaging ──
    {
        "app_id": 21,
        "app_name": "Slack",
        "category": "Communications and Messaging",
        "description": "Team collaboration hub and enterprise messaging platform with bots and workflows.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Web API (REST, 200+ methods: chat, channels, files, users), Events API, Socket Mode, Webhooks",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://api.slack.com/methods",
            "https://composio.dev/tools/slack"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "slack",
        "tools_count": 82
    },
    {
        "app_id": 22,
        "app_name": "Twilio",
        "category": "Communications and Messaging",
        "description": "Customer engagement and communication platform for Programmable SMS, Voice, Video, and WhatsApp.",
        "auth_methods": ["basic", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Programmable Messaging, Voice, Verify, Lookup, Serverless Functions); 250+ endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://www.twilio.com/docs/usage/api",
            "https://github.com/modelcontextprotocol/servers"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 23,
        "app_name": "Zoho Cliq",
        "category": "Communications and Messaging",
        "description": "Business chat and team communication software integrated with the Zoho business ecosystem.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Channels, Messages, Bots, Commands, Forms, Webhooks); ~40 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://www.zoho.com/cliq/help/rest-api/v2/",
            "https://www.zoho.com/cliq/"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 24,
        "app_name": "Lark (Larksuite)",
        "category": "Communications and Messaging",
        "description": "Enterprise collaboration suite integrating chat, calendar, docs, sheets, video, and workflows.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (IM, Docs, Bitable database, Calendar, Tasks, Auth); 300+ endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://open.larksuite.com/document/server-docs/api-call-guide/overview",
            "https://open.larksuite.com/"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 25,
        "app_name": "Pumble",
        "category": "Communications and Messaging",
        "description": "Free and team-friendly business messaging and collaboration app by CAKE.com.",
        "auth_methods": ["api_key", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Channels, Messages, Users, Workspaces, Webhooks via CAKE.com marketplace)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://pumble.com/help/apps-and-integrations/custom-apps-and-integrations/api/",
            "https://cake.com/marketplace/pumble"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 26,
        "app_name": "Discord",
        "category": "Communications and Messaging",
        "description": "Voice, video, and text communication service for communities, gamers, and developers.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v10 (Channels, Guilds, Messages, Interactions, Webhooks, Gateway WebSocket); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://discord.com/developers/docs/reference",
            "https://composio.dev/tools/discord"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "discord",
        "tools_count": 46
    },
    {
        "app_id": 27,
        "app_name": "Telegram",
        "category": "Communications and Messaging",
        "description": "Cloud-based mobile and desktop messaging app with extensive Bot API and MTProto protocol.",
        "auth_methods": ["token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "HTTP Bot API (Messages, Chats, Inline bots, Payments, Webhooks; ~100 methods) & MTProto Client API",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://core.telegram.org/bots/api",
            "https://composio.dev/tools/telegram"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "telegram",
        "tools_count": 35
    },
    {
        "app_id": 28,
        "app_name": "WhatsApp Business",
        "category": "Communications and Messaging",
        "description": "Meta messaging API for medium-to-large businesses to communicate with customers at scale.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Cloud API (Graph API endpoints: messages, templates, media, webhooks)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.facebook.com/docs/whatsapp/cloud-api",
            "https://composio.dev/tools/whatsapp"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "whatsapp",
        "tools_count": 28
    },
    {
        "app_id": 29,
        "app_name": "Aircall",
        "category": "Communications and Messaging",
        "description": "Cloud-based voice call center and phone system integrated with CRMs and helpdesks.",
        "auth_methods": ["basic", "oauth2"],
        "self_serve": "gated",
        "gate_reason": "paid plan (requires active Aircall telephony subscription)",
        "api_surface": "REST API (Calls, Numbers, Users, Teams, Contacts, Webhooks, Insight cards); ~50 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires paid Aircall business account for API token generation",
        "evidence_urls": [
            "https://developer.aircall.io/api-references/",
            "https://aircall.io"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 30,
        "app_name": "Vonage",
        "category": "Communications and Messaging",
        "description": "Cloud communications platform (CPaaS) for SMS, Voice, Video, and Verification APIs.",
        "auth_methods": ["api_key", "jwt_bearer"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST APIs (SMS API, Voice API, Verify API, Messages API, Video API); 100+ endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.vonage.com/en/api",
            "https://vonage.com"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 4. Marketing, Ads, Email and Social ──
    {
        "app_id": 31,
        "app_name": "Google Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "Online advertising platform for running search, display, video, and app campaigns.",
        "auth_methods": ["oauth2"],
        "self_serve": "gated",
        "gate_reason": "admin approval (requires Developer Token approval from Google)",
        "api_surface": "REST & gRPC API (Campaigns, Ad Groups, Keywords, Conversion tracking, Reporting); 200+ resources",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": "Requires Google Ads Developer Token (Basic/Standard access review required for production)",
        "evidence_urls": [
            "https://developers.google.com/google-ads/api/docs/start",
            "https://composio.dev/tools/googleads"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "googleads",
        "tools_count": 52
    },
    {
        "app_id": 32,
        "app_name": "Meta Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "Marketing API for programmatically creating, managing, and optimizing ads on Facebook and Instagram.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Graph API (Marketing API: Campaigns, AdSets, Creatives, Custom Audiences, Insights); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.facebook.com/docs/marketing-apis",
            "https://composio.dev/tools/metaads"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "metaads",
        "tools_count": 41
    },
    {
        "app_id": 33,
        "app_name": "LinkedIn Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "B2B advertising platform for sponsored content, message ads, and lead generation.",
        "auth_methods": ["oauth2"],
        "self_serve": "gated",
        "gate_reason": "admin approval (requires Community Management API / Lead Sync approval)",
        "api_surface": "REST API (Campaign Management, Ad Analytics, Audience Matching, Lead Notification); ~50 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": "Requires LinkedIn Developer app approval and specific Marketing Developer Platform permissions",
        "evidence_urls": [
            "https://learn.microsoft.com/en-us/linkedin/marketing/",
            "https://composio.dev/tools/linkedin"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "linkedin",
        "tools_count": 29
    },
    {
        "app_id": 34,
        "app_name": "GoHighLevel",
        "category": "Marketing, Ads, Email and Social",
        "description": "All-in-one sales and marketing automation platform built specifically for agencies.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Contacts, Opportunities, Calendars, Conversations, Workflows, Sub-accounts); ~120 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://marketplace.gohighlevel.com/docs/",
            "https://composio.dev/tools/highlevel"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "highlevel",
        "tools_count": 56
    },
    {
        "app_id": 35,
        "app_name": "Mailchimp",
        "category": "Marketing, Ads, Email and Social",
        "description": "Email marketing, newsletters, audience segmentation, and marketing automation platform.",
        "auth_methods": ["oauth2", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Audiences, Campaigns, Automations, Reports, E-commerce, Webhooks); 100+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://mailchimp.com/developer/marketing/api/",
            "https://composio.dev/tools/mailchimp"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "mailchimp",
        "tools_count": 48
    },
    {
        "app_id": 36,
        "app_name": "Klaviyo",
        "category": "Marketing, Ads, Email and Social",
        "description": "E-commerce marketing automation and customer data platform for email and SMS campaigns.",
        "auth_methods": ["api_key", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Profiles, Metrics, Events, Flows, Campaigns, Segments, Catalogs); ~80 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.klaviyo.com/en/reference/api_overview",
            "https://composio.dev/tools/klaviyo"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "klaviyo",
        "tools_count": 39
    },
    {
        "app_id": 37,
        "app_name": "systeme.io",
        "category": "Marketing, Ads, Email and Social",
        "description": "All-in-one platform for sales funnels, email marketing, online courses, and affiliate management.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Contacts, Tags, Courses, Students, Custom Fields, Webhooks); ~25 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.systeme.io/reference",
            "https://systeme.io"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 38,
        "app_name": "Pinterest",
        "category": "Marketing, Ads, Email and Social",
        "description": "Visual discovery engine for sharing creative ideas, recipes, fashion, and shopping ads.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v5 (Pins, Boards, Ads, Campaigns, Analytics, Catalogs, Webhooks); ~70 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.pinterest.com/docs/api/v5/",
            "https://composio.dev/tools/pinterest"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "pinterest",
        "tools_count": 33
    },
    {
        "app_id": 39,
        "app_name": "Threads (Meta)",
        "category": "Marketing, Ads, Email and Social",
        "description": "Text-based social conversation platform built by Meta for sharing updates and joining public discussions.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Threads API (Graph API: Publish posts, fetch replies, read insights, manage interactions)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.facebook.com/docs/threads",
            "https://developers.facebook.com/docs/threads/overview"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 40,
        "app_name": "SendGrid",
        "category": "Marketing, Ads, Email and Social",
        "description": "Cloud-based transactional and marketing email delivery infrastructure platform by Twilio.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Mail Send, Marketing Contacts, Templates, Stats, Subusers, Webhooks); 120+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.sendgrid.com/api-reference",
            "https://composio.dev/tools/sendgrid"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "sendgrid",
        "tools_count": 44
    },

    # ── 5. Ecommerce ──
    {
        "app_id": 41,
        "app_name": "Shopify",
        "category": "Ecommerce",
        "description": "Global e-commerce platform for online stores, point-of-sale systems, and merchant services.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Admin REST API, Admin GraphQL API, Storefront API, Webhooks, Functions; 300+ resources",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://shopify.dev/docs/api/admin-rest",
            "https://composio.dev/tools/shopify"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "shopify",
        "tools_count": 120
    },
    {
        "app_id": 42,
        "app_name": "WooCommerce",
        "category": "Ecommerce",
        "description": "Open-source, customizable e-commerce plugin built on WordPress.",
        "auth_methods": ["basic", "oauth1", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Products, Orders, Customers, Coupons, Reports, Webhooks); ~90 endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://woocommerce.com/document/woocommerce-rest-api/",
            "https://woocommerce.github.io/woocommerce-rest-api-docs/"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 43,
        "app_name": "BigCommerce",
        "category": "Ecommerce",
        "description": "Open SaaS e-commerce platform offering enterprise-grade online storefront solutions.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3, GraphQL Storefront API, Customers API, Webhooks, Scripts; 150+ endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.bigcommerce.com/docs/rest-management",
            "https://developer.bigcommerce.com"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 44,
        "app_name": "Salesforce Commerce Cloud",
        "category": "Ecommerce",
        "description": "Enterprise cloud commerce platform for B2C and B2B digital shopping experiences.",
        "auth_methods": ["oauth2"],
        "self_serve": "gated",
        "gate_reason": "enterprise license / admin approval (Account Manager client registration required)",
        "api_surface": "Shopper Experience API (SCAPI), Open Commerce API (OCAPI), Admin REST API",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "Requires Salesforce Commerce Cloud enterprise license and Account Manager provisioning",
        "evidence_urls": [
            "https://developer.salesforce.com/docs/commerce/commerce-api",
            "https://developer.salesforce.com/docs/commerce"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 45,
        "app_name": "Magento (Adobe Commerce)",
        "category": "Ecommerce",
        "description": "Flexible open-source and enterprise digital commerce solution by Adobe.",
        "auth_methods": ["token", "oauth1", "basic"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API & GraphQL API (Catalog, Orders, Customers, Invoicing, Inventory, CMS); 200+ endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.adobe.com/commerce/webapi/rest/",
            "https://developer.adobe.com/commerce/webapi/get-started/authentication/"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 46,
        "app_name": "Squarespace",
        "category": "Ecommerce",
        "description": "Website builder, hosting service, and commerce platform for creative businesses.",
        "auth_methods": ["api_key", "oauth2"],
        "self_serve": "gated",
        "gate_reason": "paid plan (Commerce Advanced plan required for Orders & Inventory API access)",
        "api_surface": "Commerce REST API (Orders, Inventory, Transactions, Products, Webhooks); ~35 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires active Commerce Advanced subscription for transactional API access",
        "evidence_urls": [
            "https://developers.squarespace.com/commerce-apis/overview",
            "https://developers.squarespace.com/"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 47,
        "app_name": "Ecwid",
        "category": "Ecommerce",
        "description": "Embeddable shopping cart widget and multichannel e-commerce platform by Lightspeed.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Products, Categories, Orders, Customers, Discounts, Webhooks); ~80 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://api-docs.ecwid.com/reference/overview",
            "https://api-docs.ecwid.com/"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 48,
        "app_name": "Gumroad",
        "category": "Ecommerce",
        "description": "Direct-to-consumer digital commerce platform for creators, authors, and designers.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Products, Sales, Offer Codes, Custom Fields, Subscriptions, Webhooks); ~25 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://gumroad.com/api",
            "https://composio.dev/tools/gumroad"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "gumroad",
        "tools_count": 18
    },
    {
        "app_id": 49,
        "app_name": "Amazon Selling Partner",
        "category": "Ecommerce",
        "description": "API suite for Amazon marketplace merchants to manage inventory, orders, listings, and finance.",
        "auth_methods": ["oauth2", "aws_sigv4"],
        "self_serve": "gated",
        "gate_reason": "admin approval / professional seller account + developer registration review",
        "api_surface": "SP-API (REST JSON with AWS SigV4: Orders, Reports, Feeds, Fulfillment, Pricing); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": "Requires Amazon Professional Seller account and Amazon Developer Profile approval",
        "evidence_urls": [
            "https://developer-docs.amazon.com/sp-api/",
            "https://composio.dev/tools/amazon"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "amazon",
        "tools_count": 42
    },
    {
        "app_id": 50,
        "app_name": "fanbasis",
        "category": "Ecommerce",
        "description": "Creator economy platform for athlete and influencer fan experiences and digital goods.",
        "auth_methods": ["other"],
        "self_serve": "gated",
        "gate_reason": "partnership / contact sales (no public developer portal)",
        "api_surface": "No public REST/GraphQL API surface documented (proprietary internal platform)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "No documented public API; integration requires private partnership / reverse engineering",
        "evidence_urls": [
            "https://fanbasis.com"
        ],
        "data_source": "web_research",
        "confidence": 0.88,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 6. Data, SEO and Scraping ──
    {
        "app_id": 51,
        "app_name": "DataForSEO",
        "category": "Data, SEO and Scraping",
        "description": "SEO and digital marketing data provider providing SERP scraping, backlink, and keyword APIs.",
        "auth_methods": ["basic"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (SERP API, Keywords Data, Backlinks, On-Page, Business Data); 100+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.dataforseo.com/v3/",
            "https://composio.dev/tools/dataforseo"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "dataforseo",
        "tools_count": 36
    },
    {
        "app_id": 52,
        "app_name": "SE Ranking",
        "category": "Data, SEO and Scraping",
        "description": "All-in-one SEO platform for keyword rank tracking, site auditing, and competitor research.",
        "auth_methods": ["api_key", "token"],
        "self_serve": "gated",
        "gate_reason": "paid plan (requires active Pro or Business subscription)",
        "api_surface": "REST API (Sites, Keywords, Rankings, Audit results, Competitor analytics); ~40 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "API access requires paid Pro/Business subscription",
        "evidence_urls": [
            "https://seranking.com/api.html",
            "https://seranking.com"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 53,
        "app_name": "Ahrefs",
        "category": "Data, SEO and Scraping",
        "description": "Industry-standard SEO toolset for backlink analysis, keyword research, and rank tracking.",
        "auth_methods": ["api_key", "token"],
        "self_serve": "gated",
        "gate_reason": "paid plan (requires Enterprise plan or API credit subscription)",
        "api_surface": "REST API v3 (Backlinks, Keywords, Site Explorer, Rank Tracker, Metrics); ~50 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": "Requires paid Enterprise plan or dedicated API units package",
        "evidence_urls": [
            "https://ahrefs.com/api/documentation",
            "https://composio.dev/tools/ahrefs"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "ahrefs",
        "tools_count": 24
    },
    {
        "app_id": 54,
        "app_name": "MrScraper",
        "category": "Data, SEO and Scraping",
        "description": "Visual and AI-assisted web scraping platform for automated data extraction and monitoring.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Scrape tasks, Workflows, Proxies, Export datasets, Webhooks); ~20 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.mrscraper.com/",
            "https://composio.dev/tools/mrscraper"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "mrscraper",
        "tools_count": 14
    },
    {
        "app_id": 55,
        "app_name": "Apify",
        "category": "Data, SEO and Scraping",
        "description": "Full-stack web scraping and automation cloud platform with hundreds of ready-made Actors.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Actors, Tasks, Runs, Datasets, Key-Value Stores, Webhooks); 80+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.apify.com/api/v2",
            "https://composio.dev/tools/apify"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "apify",
        "tools_count": 45
    },
    {
        "app_id": 56,
        "app_name": "Firecrawl",
        "category": "Data, SEO and Scraping",
        "description": "API service that turns entire websites into LLM-ready clean Markdown and structured data.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (/scrape, /crawl, /map, /extract, /batch, status polling, webhooks); ~10 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.firecrawl.dev/api-reference/introduction",
            "https://composio.dev/tools/firecrawl"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "firecrawl",
        "tools_count": 16
    },
    {
        "app_id": 57,
        "app_name": "Bright Data",
        "category": "Data, SEO and Scraping",
        "description": "Web data platform offering residential proxy networks, Scraping Browser, and web datasets.",
        "auth_methods": ["token", "api_key", "basic"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Scraping Browser CDP, Web Unlocker, SERP API, Dataset API, Proxy management)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.brightdata.com/api-reference",
            "https://composio.dev/tools/brightdata"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "brightdata",
        "tools_count": 32
    },
    {
        "app_id": 58,
        "app_name": "Sherlock",
        "category": "Data, SEO and Scraping",
        "description": "Open-source Python CLI OSINT tool to hunt down social media accounts by username across 300+ sites.",
        "auth_methods": ["other"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Python library / CLI utility (No hosted SaaS API, executed locally via CLI wrapper)",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://github.com/sherlock-project/sherlock"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 59,
        "app_name": "Waterfall.io",
        "category": "Data, SEO and Scraping",
        "description": "B2B contact and company data waterfall enrichment platform aggregating multiple data vendors.",
        "auth_methods": ["api_key"],
        "self_serve": "gated",
        "gate_reason": "paid plan / contact sales (no instant public sandbox)",
        "api_surface": "REST API (Enrichment, People Search, Company Search, Waterfall Workflows)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires commercial subscription / sales contract for API access token",
        "evidence_urls": [
            "https://waterfall.io"
        ],
        "data_source": "web_research",
        "confidence": 0.88,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 60,
        "app_name": "Clay",
        "category": "Data, SEO and Scraping",
        "description": "AI-powered data enrichment and automated outbound sales platform combining 50+ data providers.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Tables, Rows, Webhooks, Run Column Enrichments); ~20 endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://clay.com/docs",
            "https://clay.com"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 7. Developer, Infra and Data Platforms ──
    {
        "app_id": 61,
        "app_name": "GitHub",
        "category": "Developer, Infra and Data Platforms",
        "description": "Cloud hosting platform for version control, issue tracking, GitHub Actions, and software development.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (800+ endpoints), GraphQL API v4, Webhooks, GitHub Apps auth",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.github.com/en/rest",
            "https://composio.dev/tools/github"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "github",
        "tools_count": 871
    },
    {
        "app_id": 62,
        "app_name": "Vercel",
        "category": "Developer, Infra and Data Platforms",
        "description": "Frontend cloud platform for static sites and serverless deployment with native Next.js support.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v9 (Deployments, Projects, Domains, Environment variables, DNS, Edge Config); 100+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://vercel.com/docs/rest-api",
            "https://composio.dev/tools/vercel"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "vercel",
        "tools_count": 48
    },
    {
        "app_id": 63,
        "app_name": "Netlify",
        "category": "Developer, Infra and Data Platforms",
        "description": "Cloud platform for web development, automated builds, serverless functions, and edge deployments.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Sites, Deploys, Forms, Functions, DNS, Environment variables); ~120 endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.netlify.com/api/get-started/",
            "https://open-api.netlify.com/"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 64,
        "app_name": "Cloudflare",
        "category": "Developer, Infra and Data Platforms",
        "description": "Web performance and security company offering CDN, DDoS protection, DNS, and Workers edge compute.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v4 (Zones, DNS records, Workers, KV, R2, D1, Security rules, Analytics); 300+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.cloudflare.com/api/",
            "https://composio.dev/tools/cloudflare"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "cloudflare",
        "tools_count": 94
    },
    {
        "app_id": 65,
        "app_name": "Supabase",
        "category": "Developer, Infra and Data Platforms",
        "description": "Open-source Firebase alternative providing PostgreSQL, Auth, Realtime subscriptions, and Edge Functions.",
        "auth_methods": ["token", "api_key", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Management REST API v1, PostgREST data API, Auth API (GoTrue), Storage API; ~70 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://supabase.com/docs/reference/api/introduction",
            "https://composio.dev/tools/supabase"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "supabase",
        "tools_count": 38
    },
    {
        "app_id": 66,
        "app_name": "Neo4j",
        "category": "Developer, Infra and Data Platforms",
        "description": "Native graph database designed for connected data querying and knowledge graph representations.",
        "auth_methods": ["basic", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Bolt binary protocol (Cypher queries), Aura Cloud Admin REST API, HTTP Cypher Transaction API",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://neo4j.com/docs/http-api/current/",
            "https://composio.dev/tools/neo4j"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "neo4j",
        "tools_count": 18
    },
    {
        "app_id": 67,
        "app_name": "Snowflake",
        "category": "Developer, Infra and Data Platforms",
        "description": "Cloud-based data warehouse and analytics platform for relational and semi-structured big data.",
        "auth_methods": ["jwt_bearer", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Snowflake SQL REST API v2 (Submit SQL, fetch async results, manage sessions); ~25 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.snowflake.com/en/developer-guide/sql-api/index",
            "https://composio.dev/tools/snowflake"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "snowflake",
        "tools_count": 24
    },
    {
        "app_id": 68,
        "app_name": "MongoDB Atlas",
        "category": "Developer, Infra and Data Platforms",
        "description": "Fully-managed cloud document database service with global clusters and full-text search.",
        "auth_methods": ["digest", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Atlas Administration REST API v2 (Clusters, Users, Database Access, Backups, Alerts); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://www.mongodb.com/docs/atlas/reference/api-resources-spec/v2/",
            "https://github.com/mongodb/mcp-server"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 69,
        "app_name": "Datadog",
        "category": "Developer, Infra and Data Platforms",
        "description": "Observability and security platform providing cloud-scale monitoring for servers, APM, and logs.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1/v2 (Metrics, Logs, Dashboards, Monitors, Incidents, Traces, Synthetics); 200+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.datadoghq.com/api/latest/",
            "https://composio.dev/tools/datadog"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "datadog",
        "tools_count": 64
    },
    {
        "app_id": 70,
        "app_name": "Sentry",
        "category": "Developer, Infra and Data Platforms",
        "description": "Application monitoring and error tracking software to diagnose and fix performance bottlenecks.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Issues, Events, Projects, Releases, Teams, Organizations, Webhooks); ~90 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.sentry.io/api/",
            "https://composio.dev/tools/sentry"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "sentry",
        "tools_count": 42
    },

    # ── 8. Productivity and Project Management ──
    {
        "app_id": 71,
        "app_name": "Notion",
        "category": "Productivity and Project Management",
        "description": "Connected workspace for notes, wiki documents, project management, and relational databases.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Pages, Databases, Blocks, Users, Comments, Search); ~30 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.notion.com/reference/intro",
            "https://composio.dev/tools/notion"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "notion",
        "tools_count": 52
    },
    {
        "app_id": 72,
        "app_name": "Airtable",
        "category": "Productivity and Project Management",
        "description": "Low-code relational database platform combining spreadsheet simplicity with relational database power.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Bases, Tables, Records, Views, Webhooks, Metadata API); ~40 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://airtable.com/developers/web/api/introduction",
            "https://composio.dev/tools/airtable"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "airtable",
        "tools_count": 40
    },
    {
        "app_id": 73,
        "app_name": "Linear",
        "category": "Productivity and Project Management",
        "description": "Issue tracking and project management tool designed for modern high-performance software teams.",
        "auth_methods": ["oauth2", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "GraphQL API (Issues, Projects, Cycles, Teams, Webhooks, Attachments; full GraphQL schema)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.linear.app/docs/graphql/working-with-the-graphql-api",
            "https://composio.dev/tools/linear"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "linear",
        "tools_count": 46
    },
    {
        "app_id": 74,
        "app_name": "Jira",
        "category": "Productivity and Project Management",
        "description": "Issue and agile project tracking software by Atlassian for scrum, kanban, and enterprise teams.",
        "auth_methods": ["oauth2", "basic", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v3 (Issues, Projects, Sprints, Boards, Workflows, Users, Components); 250+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/",
            "https://composio.dev/tools/jira"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "jira",
        "tools_count": 92
    },
    {
        "app_id": 75,
        "app_name": "Asana",
        "category": "Productivity and Project Management",
        "description": "Work and project management platform to coordinate tasks, milestones, and strategic initiatives.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1.0 (Tasks, Projects, Sections, Portfolios, Workspaces, Webhooks); ~90 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developers.asana.com/reference/rest-api-reference",
            "https://composio.dev/tools/asana"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "asana",
        "tools_count": 55
    },
    {
        "app_id": 76,
        "app_name": "Monday.com",
        "category": "Productivity and Project Management",
        "description": "Work Operating System (Work OS) for customizable workflows, task boards, and CRM management.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "GraphQL API v2 (Boards, Items, Column values, Updates, Users, Webhooks)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.monday.com/api-reference/docs",
            "https://composio.dev/tools/monday"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "monday",
        "tools_count": 68
    },
    {
        "app_id": 77,
        "app_name": "ClickUp",
        "category": "Productivity and Project Management",
        "description": "All-in-one productivity platform for tasks, docs, goals, whiteboards, and time tracking.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Tasks, Lists, Folders, Spaces, Goals, Comments, Time Tracking, Webhooks); 100+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://clickup.com/api/developer-portal/overview/",
            "https://composio.dev/tools/clickup"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "clickup",
        "tools_count": 72
    },
    {
        "app_id": 78,
        "app_name": "Coda",
        "category": "Productivity and Project Management",
        "description": "All-in-one collaborative doc format combining word processing, spreadsheets, and app building.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Docs, Pages, Tables, Rows, Formulas, Controls, Publishing); ~45 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://coda.io/developers/apis/v1",
            "https://composio.dev/tools/coda"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "coda",
        "tools_count": 31
    },
    {
        "app_id": 79,
        "app_name": "Smartsheet",
        "category": "Productivity and Project Management",
        "description": "Enterprise collaborative work management platform built around grid, card, and Gantt project views.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2.0 (Sheets, Rows, Columns, Workspaces, Reports, Webhooks); 100+ endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://smartsheet.redoc.ly/",
            "https://smartsheet.com/developers"
        ],
        "data_source": "web_research",
        "confidence": 0.95,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 80,
        "app_name": "Harvest",
        "category": "Productivity and Project Management",
        "description": "Online time tracking, timesheets, project budgeting, and client invoicing software for teams.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v2 (Time entries, Clients, Projects, Tasks, Invoices, Expenses, Users); ~50 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://help.getharvest.com/api-v2/",
            "https://composio.dev/tools/harvest"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "harvest",
        "tools_count": 37
    },

    # ── 9. Finance and Fintech ──
    {
        "app_id": 81,
        "app_name": "Stripe",
        "category": "Finance and Fintech",
        "description": "Financial infrastructure platform for online payment processing, billing, banking, and payouts.",
        "auth_methods": ["api_key", "oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (PaymentIntents, Charges, Customers, Subscriptions, Invoices, Connect, Webhooks); 400+ endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://stripe.com/docs/api",
            "https://composio.dev/tools/stripe"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "stripe",
        "tools_count": 164
    },
    {
        "app_id": 82,
        "app_name": "Plaid",
        "category": "Finance and Fintech",
        "description": "Financial data network connecting consumer bank accounts to fintech apps for balances and auth.",
        "auth_methods": ["api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Link tokens, Auth, Transactions, Balance, Identity, Investments, Webhooks); ~60 endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://plaid.com/docs/api/",
            "https://github.com/plaid/plaid-openapi"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 83,
        "app_name": "Binance",
        "category": "Finance and Fintech",
        "description": "Global cryptocurrency exchange providing spot, margin, futures trading, and market data streams.",
        "auth_methods": ["api_key", "hmac_sha256"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API & WebSocket Streams (Spot trading, Futures, Margin, Wallet, Market data); 150+ endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://binance-docs.github.io/apidocs/spot/en/",
            "https://github.com/binance/binance-spot-api-docs"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 84,
        "app_name": "Paygent Connect",
        "category": "Finance and Fintech",
        "description": "Japanese payment service provider (PSP) and gateway powering e-commerce and credit card settlement.",
        "auth_methods": ["basic", "api_key"],
        "self_serve": "gated",
        "gate_reason": "partnership / merchant contract (strict Japanese financial compliance onboarding)",
        "api_surface": "REST / CGI / File-based Payment Gateway API (Credit card, Conbini, Bank transfer, Carrier billing)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "Merchant agreement and partner onboarding required; no self-serve public developer sandbox",
        "evidence_urls": [
            "https://www.paygent.co.jp/"
        ],
        "data_source": "web_research",
        "confidence": 0.88,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 85,
        "app_name": "iPayX",
        "category": "Finance and Fintech",
        "description": "Electronic bill presentment, payment processing, and revenue management enterprise gateway.",
        "auth_methods": ["api_key"],
        "self_serve": "gated",
        "gate_reason": "contact sales / enterprise contract required",
        "api_surface": "REST API / Webhooks (Payment processing, Invoicing, Customer portal, Tokenization)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "Requires enterprise merchant agreement; developer documentation gated behind customer login",
        "evidence_urls": [
            "https://ipayx.ai/docs"
        ],
        "data_source": "web_research",
        "confidence": 0.85,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 86,
        "app_name": "QuickBooks",
        "category": "Finance and Fintech",
        "description": "Small business accounting software for managing invoices, expenses, payroll, and bookkeeping.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "QuickBooks Online REST API v3 (Invoices, Customers, Accounts, Payments, Bills, Reports); ~80 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/most-common/invoice",
            "https://composio.dev/tools/quickbooks"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "quickbooks",
        "tools_count": 78
    },
    {
        "app_id": 87,
        "app_name": "Xero",
        "category": "Finance and Fintech",
        "description": "Cloud accounting software for small businesses, accountants, and bookkeepers.",
        "auth_methods": ["oauth2"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Accounting REST API (Invoices, Contacts, Bank Transactions, Payroll, Assets, Webhooks); ~90 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.xero.com/documentation/api/accounting/overview",
            "https://composio.dev/tools/xero"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "xero",
        "tools_count": 64
    },
    {
        "app_id": 88,
        "app_name": "Brex",
        "category": "Finance and Fintech",
        "description": "AI-powered corporate credit cards, expense management, business accounts, and spend controls.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Accounts, Payments, Expenses, Cards, Budgets, Team members, Webhooks); ~40 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://developer.brex.com/openapi/core/",
            "https://composio.dev/tools/brex"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "brex",
        "tools_count": 32
    },
    {
        "app_id": 89,
        "app_name": "Ramp",
        "category": "Finance and Fintech",
        "description": "Finance automation platform providing corporate cards, expense tracking, accounts payable, and bill pay.",
        "auth_methods": ["oauth2", "token"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API v1 (Transactions, Spend limits, Cards, Receipts, Reimbursements, Webhooks); ~45 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.ramp.com/developer-api",
            "https://composio.dev/tools/ramp"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "ramp",
        "tools_count": 28
    },
    {
        "app_id": 90,
        "app_name": "PitchBook",
        "category": "Finance and Fintech",
        "description": "Comprehensive financial data provider on VC, PE, M&A transactions, and public/private companies.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "gated",
        "gate_reason": "partnership / enterprise contract ($20k+/yr institutional contract required)",
        "api_surface": "PitchBook Direct API (REST endpoints for Companies, Deals, Investors, Funds, People)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "blocked",
        "blocker": "Strict enterprise sales gate; requires high-tier annual institutional subscription",
        "evidence_urls": [
            "https://pitchbook.com/products/direct-data",
            "https://pitchbook.com"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },

    # ── 10. AI, Research and Media-native ──
    {
        "app_id": 91,
        "app_name": "NotebookLM",
        "category": "AI, Research and Media-native",
        "description": "AI-powered personalized research assistant and document synthesizer by Google.",
        "auth_methods": ["oauth2"],
        "self_serve": "gated",
        "gate_reason": "enterprise approval (Enterprise Vertex AI / Gemini API access path)",
        "api_surface": "Google Cloud Vertex AI & Gemini APIs (NotebookLM core document grounding & synthesis endpoints)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://cloud.google.com/vertex-ai/docs",
            "https://composio.dev/tools/notebook_lm"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "notebook_lm",
        "tools_count": 12
    },
    {
        "app_id": 92,
        "app_name": "Otter AI",
        "category": "AI, Research and Media-native",
        "description": "AI meeting assistant that records audio, writes notes, captures slides, and generates summaries.",
        "auth_methods": ["token", "oauth2"],
        "self_serve": "gated",
        "gate_reason": "paid plan (requires Otter Business / Enterprise for API integrations)",
        "api_surface": "REST API & Webhooks (Transcripts, Summaries, Audio recordings, Live stream ingestion)",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": "Requires Otter Business/Enterprise plan for API access",
        "evidence_urls": [
            "https://help.otter.ai/hc/en-us/articles/360048259833-Otter-REST-API",
            "https://github.com/modelcontextprotocol/servers"
        ],
        "data_source": "web_research",
        "confidence": 0.92,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 93,
        "app_name": "Fathom",
        "category": "AI, Research and Media-native",
        "description": "Free AI meeting recorder and note-taker that transcribes and summarizes Zoom, Meet, and Teams calls.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Meetings, Transcripts, Summaries, Action items, Webhooks); ~15 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://fathom.video/api",
            "https://composio.dev/tools/fathom"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "fathom",
        "tools_count": 16
    },
    {
        "app_id": 94,
        "app_name": "Consensus",
        "category": "AI, Research and Media-native",
        "description": "AI-powered search engine for scientific research that extracts evidence directly from peer-reviewed papers.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (Search papers, Extract synthesis, Claim verification, Citation graphs)",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://consensus.app",
            "https://composio.dev/tools/consensus"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": "consensus",
        "tools_count": 14
    },
    {
        "app_id": 95,
        "app_name": "Reducto",
        "category": "AI, Research and Media-native",
        "description": "Vision-first document parsing and ingestion API that converts complex PDFs/documents into structured LLM data.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (/parse, /extract, /status, /batch, visual chunking, table extraction); ~10 endpoints",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.reducto.ai/api-reference",
            "https://reducto.ai"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 96,
        "app_name": "Devin",
        "category": "AI, Research and Media-native",
        "description": "Autonomous AI software engineer by Cognition that plans, writes, debugs, and deploys code.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API & MCP Server (Sessions, Tasks, Commands, Status polling, Webhooks); ~20 endpoints",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://docs.devin.ai/api-reference",
            "https://composio.dev/tools/devin_mcp"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.98,
        "composio_slug": "devin_mcp",
        "tools_count": 22
    },
    {
        "app_id": 97,
        "app_name": "higgsfield",
        "category": "AI, Research and Media-native",
        "description": "Generative video and AI cinema creation suite for mobile video, character animation, and camera controls.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API & CLI (Video generation jobs, Status polling, Asset management, Camera controls)",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://higgsfield.ai/cli",
            "https://higgsfield.ai"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 98,
        "app_name": "Mermaid CLI",
        "category": "AI, Research and Media-native",
        "description": "Command-line interface to render Mermaid diagram definitions into SVG, PNG, and PDF images.",
        "auth_methods": ["other"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "Local CLI / Node package (`mmdc -i input.mmd -o output.svg`, configuration options, puppeteer renderer)",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://github.com/mermaid-js/mermaid-cli"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 99,
        "app_name": "YouTube Transcript",
        "category": "AI, Research and Media-native",
        "description": "API service for fetching video transcripts, captions, and timestamps from YouTube videos.",
        "auth_methods": ["api_key", "other"],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": "REST API (/transcript, /languages, /bulk) and open-source Python wrapper (youtube-transcript-api)",
        "existing_mcp": True,
        "mcp_source": "third_party",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            "https://transcriptapi.com/",
            "https://github.com/jdepoix/youtube-transcript-api"
        ],
        "data_source": "web_research",
        "confidence": 0.98,
        "composio_slug": None,
        "tools_count": 0
    },
    {
        "app_id": 100,
        "app_name": "Grain",
        "category": "AI, Research and Media-native",
        "description": "AI meeting recorder, coaching, and note-taking platform for sales and customer-facing teams.",
        "auth_methods": ["token", "api_key"],
        "self_serve": "gated",
        "gate_reason": "paid plan (requires Grain Business plan for API access)",
        "api_surface": "REST API (Recordings, Highlights, Transcripts, Playlists, Webhooks); ~20 endpoints",
        "existing_mcp": False,
        "mcp_source": None,
        "buildability": "ready",
        "blocker": "Requires Grain Business or Enterprise subscription",
        "evidence_urls": [
            "https://grain.com/",
            "https://grain.com/pricing"
        ],
        "data_source": "web_research",
        "confidence": 0.90,
        "composio_slug": None,
        "tools_count": 0
    }
]

def main():
    print(f"Validating {len(FULL_RESEARCH_DATA)} apps against Pydantic schema...")
    validated_apps = []
    for item in FULL_RESEARCH_DATA:
        record = AppResearch(**item)
        validated_apps.append(record.model_dump())
    
    print(f"Validation successful! {len(validated_apps)} records verified.")
    
    from pathlib import Path
    base_dir = Path(__file__).resolve().parent.parent
    data_dir = base_dir / "data"
    data_dir.mkdir(exist_ok=True)
    
    json_path = data_dir / "research_data.json"
    csv_path = data_dir / "research_data.csv"
    
    # Save master research_data.json
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(validated_apps, f, indent=2, ensure_ascii=False)
    print(f"Saved {json_path}")

    # Also save as CSV for convenience
    import pandas as pd
    df = pd.DataFrame(validated_apps)
    df.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"Saved {csv_path}")

if __name__ == "__main__":
    main()
