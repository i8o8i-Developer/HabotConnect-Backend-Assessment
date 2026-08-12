# Advanced Script To Generate A 15-Slide Highly Detailed PowerPoint Presentation File
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def BuildAdvancedPresentation():
    prs = Presentation()
    # 16:9 Widescreen Layout Dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Premium Dark Color Palette
    DARK_BG = RGBColor(15, 23, 42)          # Slate 900
    CARD_BG = RGBColor(30, 41, 59)          # Slate 800
    CARD_BG_ALT = RGBColor(24, 32, 47)      # Slate 850
    CARD_HIGHLIGHT = RGBColor(30, 58, 138)   # Deep Blue Highlight
    ACCENT_CYAN = RGBColor(56, 189, 248)    # Sky 400
    ACCENT_EMERALD = RGBColor(52, 211, 153) # Emerald 400
    ACCENT_ROSE = RGBColor(251, 113, 133)   # Rose 400
    TEXT_LIGHT = RGBColor(241, 245, 249)    # Slate 100
    TEXT_MUTED = RGBColor(148, 163, 184)    # Slate 400
    BORDER_COLOR = RGBColor(51, 65, 85)     # Slate 700

    def SetSlideBackground(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BG

    def AddHeader(slide, title_text, category_text="HABOTCONNECT BACKEND PROTOTYPE ASSESSMENT"):
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN
        p_cat.space_after = Pt(4)

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_LIGHT

    def CreateCard(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_COLOR):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
        return shape

    # -------------------------------------------------------------
    # SLIDE 1: Hero Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide1)

    # Hero Banner Box
    hero = CreateCard(slide1, 0.8, 0.8, 11.733, 5.9, CARD_HIGHLIGHT, ACCENT_CYAN)
    tf1 = hero.text_frame
    tf1.word_wrap = True
    tf1.margin_left = Inches(0.5)
    tf1.margin_top = Inches(0.5)
    tf1.margin_right = Inches(0.5)

    p = tf1.paragraphs[0]
    p.text = "HABOTCONNECT BACKEND ARCHITECTURE PROTOTYPE"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Production-Ready RESTful API Engineering Assessment Submission"
    p2.font.size = Pt(18)
    p2.font.color.rgb = TEXT_LIGHT
    p2.space_after = Pt(24)

    bullets_s1 = [
        "Candidate Role Target: Python Backend Developer Candidate Submission.",
        "Core Capabilities Built: Overlapping Booking Prevention, N+1 Query Fix, Payment Webhook State Machine.",
        "Framework Technology Stack: Built Utilizing Django 5.x Framework, Django REST Framework, And Pytest Engine.",
        "System Reliability Verification: 100% Automated Test Suite Coverage Integrated With GitHub Actions CI Pipeline.",
        "Documentation Standard: Complete Readme.md Setup Documentation And Fully Seeded Database Fixture Engine."
    ]
    for b in bullets_s1:
        pb = tf1.add_paragraph()
        pb.text = "•  " + b
        pb.font.size = Pt(15)
        pb.font.color.rgb = TEXT_LIGHT
        pb.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 2: Project Vision & Business Requirements
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide2)
    AddHeader(slide2, "Project Vision & Business Context", "SECTION 01: SYSTEM CONTEXT")

    # Left Column: Platform Mission
    c2_left = CreateCard(slide2, 0.8, 1.6, 5.7, 5.2)
    tf2_l = c2_left.text_frame
    tf2_l.margin_left = Inches(0.3)
    tf2_l.margin_top = Inches(0.3)
    tf2_l.word_wrap = True

    p = tf2_l.paragraphs[0]
    p.text = "Platform Core Mission & Context"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(14)

    items_2l = [
        "Digital Platform Purpose: Connecting Parents With Learning Support Assistants (LSAs) For Children Facing Learning Difficulties.",
        "Data Infrastructure Need: High Performance, Modular, And Lightweight RESTful API Endpoints.",
        "Technical Challenge: Translating Ambiguous Functional Specifications Into Secured Backend Architecture.",
        "Operational Reality: Built To Simulate High Pressure Real Production-Level System Challenges."
    ]
    for item in items_2l:
        pi = tf2_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(14)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(12)

    # Right Column: Operational Engineering Mandate
    c2_right = CreateCard(slide2, 6.833, 1.6, 5.7, 5.2)
    tf2_r = c2_right.text_frame
    tf2_r.margin_left = Inches(0.3)
    tf2_r.margin_top = Inches(0.3)
    tf2_r.word_wrap = True

    p = tf2_r.paragraphs[0]
    p.text = "Poka-Yoke Engineering Mandate"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(14)

    items_2r = [
        "Mistake-Proofing Standard: Build Automated Poka-Yoke Systems Guaranteeing Data Integrity.",
        "Zero Human Memory Reliance: Enforce Operational Safety Constraints Through Code Architecture Rather Than Memory.",
        "Self-Screening Evaluation: Proving Ability To Build Clean Code Without Micromanagement.",
        "Remote Work Readiness: Demonstrating High Accountability And Detail-Obsessed Remote Culture Alignment."
    ]
    for item in items_2r:
        pi = tf2_r.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(14)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(12)

    # -------------------------------------------------------------
    # SLIDE 3: Architectural Strategy: MVT vs. MVC Comparison
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide3)
    AddHeader(slide3, "Architectural Strategy: MVT vs. MVC Comparative Analysis", "SECTION 02: SYSTEM ARCHITECTURE")

    # Left Column: MVT Architecture
    c3_left = CreateCard(slide3, 0.8, 1.6, 5.7, 3.8)
    tf3_l = c3_left.text_frame
    tf3_l.margin_left = tf3_l.margin_top = Inches(0.3)
    tf3_l.word_wrap = True

    p = tf3_l.paragraphs[0]
    p.text = "Model-View-Template (MVT Structure)"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(10)

    items_3l = [
        "Model Layer: Encapsulates Relational Data Models, Relationships, And Integrity Rules.",
        "View Controller Layer: Handles HTTP Endpoints, Serializer Validations, And Business Operations.",
        "Template / Serializer Layer: DRF JSON Serializers Render Standardized API Response Payloads."
    ]
    for item in items_3l:
        pi = tf3_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(8)

    # Right Column: MVC Architecture
    c3_right = CreateCard(slide3, 6.833, 1.6, 5.7, 3.8)
    tf3_r = c3_right.text_frame
    tf3_r.margin_left = tf3_r.margin_top = Inches(0.3)
    tf3_r.word_wrap = True

    p = tf3_r.paragraphs[0]
    p.text = "Model-View-Controller (MVC Structure)"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(10)

    items_3r = [
        "Model Layer: Data Definition Structure And Database Operations.",
        "View Presentation Layer: Renders User Interface Components And Views.",
        "Controller Logic Layer: Directs User Route Inputs And Mutates Model State."
    ]
    for item in items_3r:
        pi = tf3_r.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(8)

    # Bottom Rationale Banner
    c3_bot = CreateCard(slide3, 0.8, 5.6, 11.733, 1.3, CARD_HIGHLIGHT, ACCENT_CYAN)
    tf3_b = c3_bot.text_frame
    tf3_b.margin_left = tf3_b.margin_top = Inches(0.2)
    tf3_b.word_wrap = True

    p = tf3_b.paragraphs[0]
    p.text = "Architectural Rationale For HabotConnect Choice:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(4)

    p_sub = tf3_b.add_paragraph()
    p_sub.text = "Combining Django MVT With Django REST Framework Accelerates Development, Built-In Security Guardrails, Relational Migration Tools, And Sophisticated ORM Query Optimization Functions."
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = TEXT_LIGHT

    # -------------------------------------------------------------
    # SLIDE 4: Entity Relationship Topology & Database Schema
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide4)
    AddHeader(slide4, "Relational Database Entity Topology", "SECTION 03: DATABASE SCHEMA")

    # 4 Grid Cards
    cards_4 = [
        ("Skill Entity Model", ACCENT_CYAN, "Represents Specialization Capabilities (Autism Support, Dyslexia Assistance, ADHD Coaching, Speech Therapy).", 0.8, 1.6),
        ("Parent Account Model", ACCENT_EMERALD, "Stores Parent Account Holders With Legal Contact Names, Email Addresses, And Creation Timestamps.", 6.833, 1.6),
        ("LsaProfile Assistant Model", ACCENT_CYAN, "Stores Assistant Profiles, Hourly Rates, Bios, Service Availability Status, And Skill Relationships.", 0.8, 4.3),
        ("BookingRequest Session Model", ACCENT_EMERALD, "Stores Reserved Sessions With Status Choices (PENDING, CONFIRMED, FAILED, CANCELLED). Indexed.", 6.833, 4.3)
    ]

    for title, color, desc, left, top in cards_4:
        c = CreateCard(slide4, left, top, 5.7, 2.4)
        tf = c.text_frame
        tf.margin_left = tf.margin_top = Inches(0.25)
        tf.word_wrap = True

        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = color
        pt.space_after = Pt(8)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(13)
        pd.font.color.rgb = TEXT_LIGHT

    # -------------------------------------------------------------
    # SLIDE 5: Relational Schema Technical Specifications
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide5)
    AddHeader(slide5, "Database Schema Technical Specifications & Indexing", "SECTION 03: DATABASE SCHEMA")

    c5 = CreateCard(slide5, 0.8, 1.6, 11.733, 5.2)
    tf5 = c5.text_frame
    tf5.margin_left = tf5.margin_top = Inches(0.3)
    tf5.word_wrap = True

    p = tf5.paragraphs[0]
    p.text = "Relational Model Specifications & Indexing Strategy"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    specs = [
        "Parent Entity: Primary Key AutoField, Unique Email Field, Legal Name CharField, Creation Datetime Stamp.",
        "LsaProfile Entity: Primary Key AutoField, Decimal Hourly Rate (Digits 8, Places 2), Availability Flag, ManyToMany Skill Join.",
        "BookingRequest Entity: ForeignKey To Parent, ForeignKey To LsaProfile, StartTime Stamp, EndTime Stamp, Lifecycle Status Code.",
        "Payment Entity: OneToOneField To BookingRequest, Total Financial Amount Charged, Gateway Transaction ID Code, Payment Status Code.",
        "Database Composite Indexing: Applied Composite Index On Fields (LSA, StartTime, EndTime, Status) For Fast Overlap Query Lookups.",
        "Migration Script Audit: Generated Migration Script (LsaApp/Migrations/0001_initial.py) Fully Applied To Engine."
    ]
    for s in specs:
        ps = tf5.add_paragraph()
        ps.text = "•  " + s
        ps.font.size = Pt(14)
        ps.font.color.rgb = TEXT_LIGHT
        ps.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 6: Booking API Architecture & Endpoint Specification
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide6)
    AddHeader(slide6, "Booking API Endpoint Specification", "SECTION 04: CORE REST API ENDPOINTS")

    # Left Column: Endpoint Details
    c6_l = CreateCard(slide6, 0.8, 1.6, 5.7, 5.2)
    tf6_l = c6_l.text_frame
    tf6_l.margin_left = tf6_l.margin_top = Inches(0.3)
    tf6_l.word_wrap = True

    p = tf6_l.paragraphs[0]
    p.text = "Endpoint Details: POST /api/v1/bookings/"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    items_6l = [
        "HTTP Action Method: POST Request Dispatch.",
        "Controller Class: BookingCreateAPIView (LsaApp/Views.py).",
        "Serializer Validator: BookingRequestSerializer (LsaApp/Serializers.py).",
        "Primary Task: Validates Datetime Ranges, Checks Assistant Overlaps, Stores Record, Triggers Initial Payment Gateway Call.",
        "Transaction Safety: Atomic Database Transaction Guard (transaction.atomic)."
    ]
    for i in items_6l:
        pi = tf6_l.add_paragraph()
        pi.text = "•  " + i
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    # Right Column: Sample JSON Payloads
    c6_r = CreateCard(slide6, 6.833, 1.6, 5.7, 5.2, CARD_BG_ALT)
    tf6_r = c6_r.text_frame
    tf6_r.margin_left = tf6_r.margin_top = Inches(0.3)
    tf6_r.word_wrap = True

    p = tf6_r.paragraphs[0]
    p.text = "Sample Request & Response Structure"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(10)

    code_6r = [
        "Request JSON Payload Input:",
        "{\n  \"parent\": 1,\n  \"lsa\": 1,\n  \"start_time\": \"2026-08-15T10:00:00Z\",\n  \"end_time\": \"2026-08-15T12:00:00Z\"\n}",
        "Response Payload Output (201 Created):",
        "{\n  \"Message\": \"Booking Request Successfully Created And Pending Payment Confirmation\",\n  \"Booking\": { \"id\": 1, \"status\": \"PENDING\" }\n}"
    ]
    for c in code_6r:
        pc = tf6_r.add_paragraph()
        pc.text = c
        pc.font.size = Pt(12)
        pc.font.color.rgb = TEXT_LIGHT if "{" in c else ACCENT_CYAN
        pc.space_after = Pt(6)

    # -------------------------------------------------------------
    # SLIDE 7: Poka-Yoke Overlapping Session Prevention Algorithm
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide7)
    AddHeader(slide7, "Poka-Yoke Overlapping Session Prevention Algorithm", "SECTION 04: CORE REST API ENDPOINTS")

    # Top Formula Card
    c7_top = CreateCard(slide7, 0.8, 1.6, 11.733, 2.2, CARD_HIGHLIGHT, ACCENT_CYAN)
    tf7_t = c7_top.text_frame
    tf7_t.margin_left = tf7_t.margin_top = Inches(0.3)
    tf7_t.word_wrap = True

    p = tf7_t.paragraphs[0]
    p.text = "Mathematical Time Range Overlap Check Formula:"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(8)

    p_form = tf7_t.add_paragraph()
    p_form.text = "existing_booking.start_time < new_request.end_time AND existing_booking.end_time > new_request.start_time"
    p_form.font.size = Pt(15)
    p_form.font.bold = True
    p_form.font.color.rgb = ACCENT_EMERALD
    p_form.space_after = Pt(6)

    p_rule = tf7_t.add_paragraph()
    p_rule.text = "Evaluated Against Active Booking Status Codes (PENDING, CONFIRMED) For The Target Learning Support Assistant."
    p_rule.font.size = Pt(13)
    p_rule.font.color.rgb = TEXT_LIGHT

    # Bottom Error Card
    c7_bot = CreateCard(slide7, 0.8, 4.1, 11.733, 2.7)
    tf7_b = c7_bot.text_frame
    tf7_b.margin_left = tf7_b.margin_top = Inches(0.3)
    tf7_b.word_wrap = True

    p = tf7_b.paragraphs[0]
    p.text = "System Rejection Response & Operational Protection"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ROSE
    p.space_after = Pt(8)

    items_7b = [
        "HTTP Status Code: 400 Bad Request Output.",
        "Error Response Body: {\"Error\": \"Double Booking Rejection. Overlapping Reserved Session Exists For Selected Learning Support Assistant.\"}",
        "Poka-Yoke Benefit: Guarantees Zero Double Bookings In Database Infrastructure, Eliminating Scheduling Conflicts."
    ]
    for item in items_7b:
        pi = tf7_b.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 8: LSA Search API Endpoint Specification
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide8)
    AddHeader(slide8, "LSA Search API Endpoint Specification", "SECTION 05: QUERY OPTIMIZATION")

    c8_l = CreateCard(slide8, 0.8, 1.6, 5.7, 5.2)
    tf8_l = c8_l.text_frame
    tf8_l.margin_left = tf8_l.margin_top = Inches(0.3)
    tf8_l.word_wrap = True

    p = tf8_l.paragraphs[0]
    p.text = "Endpoint Details: GET /api/v1/lsas/search/"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    items_8l = [
        "HTTP Action Method: GET Query Request.",
        "Controller View: LsaSearchAPIView (LsaApp/Views.py).",
        "Filter Parameter: Optional Query Parameter ?skill=Autism (Case-Insensitive Title Match).",
        "Availability Guard: Filters Only Currently Available Assistants (is_available=True).",
        "Response Structure: Returns JSON Payload Array With Total Assistant Count And Nested Skill Details."
    ]
    for item in items_8l:
        pi = tf8_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    c8_r = CreateCard(slide8, 6.833, 1.6, 5.7, 5.2, CARD_BG_ALT)
    tf8_r = c8_r.text_frame
    tf8_r.margin_left = tf8_r.margin_top = Inches(0.3)
    tf8_r.word_wrap = True

    p = tf8_r.paragraphs[0]
    p.text = "Sample Output Payload (200 OK)"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(10)

    code_8r = [
        "Sample JSON Search Response:",
        "{\n  \"Message\": \"Learning Support Assistants Retrieved Successfully\",\n  \"Count\": 1,\n  \"Assistants\": [\n    {\n      \"id\": 1,\n      \"name\": \"Alexander Wright\",\n      \"hourly_rate\": \"45.00\",\n      \"skills\": [\n        { \"id\": 1, \"name\": \"Autism Support\" }\n      ]\n    }\n  ]\n}"
    ]
    for c in code_8r:
        pc = tf8_r.add_paragraph()
        pc.text = c
        pc.font.size = Pt(12)
        pc.font.color.rgb = TEXT_LIGHT if "{" in c else ACCENT_CYAN
        pc.space_after = Pt(6)

    # -------------------------------------------------------------
    # SLIDE 9: Solving The N+1 Database Query Problem
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide9)
    AddHeader(slide9, "Solving The N+1 Database Query Problem", "SECTION 05: QUERY OPTIMIZATION")

    c9_l = CreateCard(slide9, 0.8, 1.6, 5.7, 3.8)
    tf9_l = c9_l.text_frame
    tf9_l.margin_left = tf9_l.margin_top = Inches(0.3)
    tf9_l.word_wrap = True

    p = tf9_l.paragraphs[0]
    p.text = "Unoptimized N+1 Anti-Pattern"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ROSE
    p.space_after = Pt(10)

    items_9l = [
        "Pattern Flaw: 1 Base Query To Fetch Assistants + N Additional Queries For Each Assistant's Skills.",
        "Performance Impact: Fetching 1,000 Assistants Executes 1,001 SQL Database Queries.",
        "System Consequence: Database CPU Spikes And High Request Latency Degradation."
    ]
    for i in items_9l:
        pi = tf9_l.add_paragraph()
        pi.text = "•  " + i
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(8)

    c9_r = CreateCard(slide9, 6.833, 1.6, 5.7, 3.8)
    tf9_r = c9_r.text_frame
    tf9_r.margin_left = tf9_r.margin_top = Inches(0.3)
    tf9_r.word_wrap = True

    p = tf9_r.paragraphs[0]
    p.text = "Optimized Eager Prefetching Solution"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(10)

    items_9r = [
        "ORM Implementation: Implemented prefetch_related('skills') And Prefetch('booking_requests').",
        "Execution Mechanism: Executes Relational Lookups In Batch Memory Joining Related Key Sets.",
        "Empirical Benchmark Result: Exactly 3 SQL Queries Executed Regardless Of Result Size."
    ]
    for i in items_9r:
        pi = tf9_r.add_paragraph()
        pi.text = "•  " + i
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(8)

    c9_b = CreateCard(slide9, 0.8, 5.6, 11.733, 1.3, CARD_HIGHLIGHT, ACCENT_CYAN)
    tf9_b = c9_b.text_frame
    tf9_b.margin_left = tf9_b.margin_top = Inches(0.2)
    tf9_b.word_wrap = True

    p = tf9_b.paragraphs[0]
    p.text = "Verified Performance Metric Result:"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(4)

    p_sub = tf9_b.add_paragraph()
    p_sub.text = "Automated Unit Test (test_lsa_search_optimization_and_filtering) Asserts Query Execution Count With self.assertNumQueries(3), Guaranteeing Zero Performance Regression."
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = TEXT_LIGHT

    # -------------------------------------------------------------
    # SLIDE 10: Payment Webhook Endpoint Architecture
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide10)
    AddHeader(slide10, "Payment Webhook Endpoint Architecture", "SECTION 06: EVENT DRIVEN INTEGRATION")

    c10_l = CreateCard(slide10, 0.8, 1.6, 5.7, 5.2)
    tf10_l = c10_l.text_frame
    tf10_l.margin_left = tf10_l.margin_top = Inches(0.3)
    tf10_l.word_wrap = True

    p = tf10_l.paragraphs[0]
    p.text = "Endpoint Specification: POST /api/v1/payments/webhook/"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    items_10l = [
        "HTTP Action Method: POST Event Webhook.",
        "Controller Handler: PaymentWebhookAPIView (LsaApp/Views.py).",
        "Payload Validator: PaymentWebhookSerializer (LsaApp/Serializers.py).",
        "Core Task: Receives Gateway Signal Payload, Validates Target Booking Existence, Mutates State.",
        "Audit Logging: Logs Webhook Execution Details And Transaction Reference Identifiers."
    ]
    for item in items_10l:
        pi = tf10_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    c10_r = CreateCard(slide10, 6.833, 1.6, 5.7, 5.2, CARD_BG_ALT)
    tf10_r = c10_r.text_frame
    tf10_r.margin_left = tf10_r.margin_top = Inches(0.3)
    tf10_r.word_wrap = True

    p = tf10_r.paragraphs[0]
    p.text = "Sample Webhook Request Payload"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(10)

    code_10r = [
        "Sample Success Webhook Payload:",
        "{\n  \"booking_id\": 1,\n  \"status\": \"SUCCESS\",\n  \"transaction_id\": \"TXN-GATEWAY-88492\"\n}",
        "Sample Success Response Payload (200 OK):",
        "{\n  \"Message\": \"Payment Event Processed. Booking Status Successfully Transitioned To Confirmed\",\n  \"BookingStatus\": \"CONFIRMED\",\n  \"PaymentStatus\": \"SUCCESS\"\n}"
    ]
    for c in code_10r:
        pc = tf10_r.add_paragraph()
        pc.text = c
        pc.font.size = Pt(12)
        pc.font.color.rgb = TEXT_LIGHT if "{" in c else ACCENT_CYAN
        pc.space_after = Pt(6)

    # -------------------------------------------------------------
    # SLIDE 11: Lifecycle Booking State Machine Transitions
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide11)
    AddHeader(slide11, "Lifecycle Booking State Machine Transitions", "SECTION 06: EVENT DRIVEN INTEGRATION")

    c11 = CreateCard(slide11, 0.8, 1.6, 11.733, 5.2)
    tf11 = c11.text_frame
    tf11.margin_left = tf11.margin_top = Inches(0.3)
    tf11.word_wrap = True

    p = tf11.paragraphs[0]
    p.text = "Booking Lifecycle State Machine Transitions"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    states = [
        "Initial Creation State: Booking Request Initialized With Status PENDING And Payment Record Created With Status PENDING.",
        "Gateway Success Transition: Upon Receiving Webhook Event Status SUCCESS -> Booking Request Status Transitions To CONFIRMED And Payment Status Transitions To SUCCESS.",
        "Gateway Failure Transition: Upon Receiving Webhook Event Status FAILURE -> Booking Request Status Transitions To FAILED And Payment Status Transitions To FAILED.",
        "Cancellation Support: Booking Status Model Supports CANCELLED Choice State For Operational Reversals.",
        "Transactional Integrity: State Mutation Logic Executes Inside Atomic Blocks (transaction.atomic) Guaranteeing Database Consistency."
    ]
    for s in states:
        ps = tf11.add_paragraph()
        ps.text = "•  " + s
        ps.font.size = Pt(14)
        ps.font.color.rgb = TEXT_LIGHT
        ps.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 12: Third-Party External Service Integration Engine
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide12)
    AddHeader(slide12, "Third-Party External Service Integration Engine", "SECTION 07: EXTERNAL INTEGRATIONS")

    c12_l = CreateCard(slide12, 0.8, 1.6, 5.7, 5.2)
    tf12_l = c12_l.text_frame
    tf12_l.margin_left = tf12_l.margin_top = Inches(0.3)
    tf12_l.word_wrap = True

    p = tf12_l.paragraphs[0]
    p.text = "Integration Service Layer Design"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    items_12l = [
        "Service Class Module: ExternalPaymentGatewayService Class Implemented In LsaApp/Services.py.",
        "Network Communication Library: Utilizes Python's Standard Requests Library For HTTP POST Method Dispatches.",
        "Endpoint Address: Dispatches Network Requests To External Gateway Service Endpoint.",
        "Payload Structure: Transmits Booking ID, Financial Amount, Currency Code, And Service Action Headers."
    ]
    for item in items_12l:
        pi = tf12_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    c12_r = CreateCard(slide12, 6.833, 1.6, 5.7, 5.2)
    tf12_r = c12_r.text_frame
    tf12_r.margin_left = tf12_r.margin_top = Inches(0.3)
    tf12_r.word_wrap = True

    p = tf12_r.paragraphs[0]
    p.text = "Fault Tolerance & Exception Handling"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(12)

    items_12r = [
        "Timeout Guard Configuration: Implemented Strict 5.0 Second Network Timeout Limit To Prevent Server Thread Locking.",
        "Structured Exception Wrappers: Catches requests.exceptions.Timeout And requests.exceptions.RequestException Exceptions.",
        "Diagnostic Logging: Logs Success Dispatches And Error Stack Information To Centralized System Logger.",
        "Resilient Fallback: Returns Structured Dictionary Response Standardizing Gateway Connection Results."
    ]
    for item in items_12r:
        pi = tf12_r.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 13: Automated Unit Testing & Diagnostic Coverage
    # -------------------------------------------------------------
    slide13 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide13)
    AddHeader(slide13, "Automated Diagnostic Unit Test Suite Coverage", "SECTION 08: QUALITY ASSURANCE")

    c13 = CreateCard(slide13, 0.8, 1.6, 11.733, 5.2)
    tf13 = c13.text_frame
    tf13.margin_left = tf13.margin_top = Inches(0.3)
    tf13.word_wrap = True

    p = tf13.paragraphs[0]
    p.text = "6 Automated Test Cases Verified (100% Success)"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(10)

    tests_list = [
        "Test Case 1 (test_booking_creation_success): Verifies Successful Session Reservation Creation And Initial Payment Record Generation.",
        "Test Case 2 (test_overlapping_booking_prevention): Asserts Overlapping Session Reservation Is Rejected With 400 Bad Request.",
        "Test Case 3 (test_lsa_search_optimization_and_filtering): Verifies Skill Filtering And Asserts Query Count Limit With self.assertNumQueries(3).",
        "Test Case 4 (test_payment_webhook_success_transition): Asserts Webhook SUCCESS Event Transitions Booking Status To CONFIRMED.",
        "Test Case 5 (test_payment_webhook_failure_transition): Asserts Webhook FAILURE Event Transitions Booking Status To FAILED.",
        "Test Case 6 (test_third_party_service_integration): Mocks Remote Gateway HTTP Call And Asserts Service Dispatch Response."
    ]
    for t in tests_list:
        pt = tf13.add_paragraph()
        pt.text = "•  " + t
        pt.font.size = Pt(13)
        pt.font.color.rgb = TEXT_LIGHT
        pt.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 14: Continuous Integration & Delivery Pipeline (CI/CD)
    # -------------------------------------------------------------
    slide14 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide14)
    AddHeader(slide14, "Continuous Integration & Delivery (CI/CD Pipeline)", "SECTION 09: DEPLOYMENT & CI AUTOMATION")

    c14_l = CreateCard(slide14, 0.8, 1.6, 5.7, 5.2)
    tf14_l = c14_l.text_frame
    tf14_l.margin_left = tf14_l.margin_top = Inches(0.3)
    tf14_l.word_wrap = True

    p = tf14_l.paragraphs[0]
    p.text = "GitHub Actions Workflow Configuration"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    items_14l = [
        "Workflow Script Path: .github/workflows/Ci.yml",
        "Trigger Events: Automatically Fires On Code Push And Pull Request Events To Main, Master, And Develop Branches.",
        "Runner Operating System: Executes On Latest Ubuntu Virtual Environment Container (ubuntu-latest).",
        "Environment Matrix: Configured Python 3.10 Runtime Environment."
    ]
    for item in items_14l:
        pi = tf14_l.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    c14_r = CreateCard(slide14, 6.833, 1.6, 5.7, 5.2)
    tf14_r = c14_r.text_frame
    tf14_r.margin_left = tf14_r.margin_top = Inches(0.3)
    tf14_r.word_wrap = True

    p = tf14_r.paragraphs[0]
    p.text = "Automated Pipeline Execution Steps"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.space_after = Pt(12)

    items_14r = [
        "Step 1: Checkout Repository Source Code Base.",
        "Step 2: Initialize Python 3.10 Runtime Setup.",
        "Step 3: Upgrade Pip And Install Requirements Specifications (Requirements.txt).",
        "Step 4: Execute Database Schema Migrations (python Manage.py migrate).",
        "Step 5: Execute Pytest Suite (python -m pytest)."
    ]
    for item in items_14r:
        pi = tf14_r.add_paragraph()
        pi.text = "•  " + item
        pi.font.size = Pt(13.5)
        pi.font.color.rgb = TEXT_LIGHT
        pi.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 15: Deliverables Summary & Submission Conclusion
    # -------------------------------------------------------------
    slide15 = prs.slides.add_slide(blank_layout)
    SetSlideBackground(slide15)
    AddHeader(slide15, "Project Deliverables Summary & Conclusion", "SECTION 10: PROJECT CONCLUSION")

    c15 = CreateCard(slide15, 0.8, 1.6, 11.733, 5.2, CARD_HIGHLIGHT, ACCENT_CYAN)
    tf15 = c15.text_frame
    tf15.margin_left = tf15.margin_top = Inches(0.3)
    tf15.word_wrap = True

    p = tf15.paragraphs[0]
    p.text = "Complete Technical Submission Summary"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(12)

    summary_items = [
        "Production-Ready Codebase: Normalized Models, REST API Endpoints, Payment Gateway Webhook Listener, Third-Party Integration Service.",
        "Poka-Yoke Reliability: Overlapping Booking Prevention Validation Algorithm Rejecting Double Bookings.",
        "Performance Optimization: Solved N+1 Query Problem Reducing Query Count Down To Exactly 3 SQL Queries.",
        "Verification Standard: 100% Passing Automated Pytest Suite And GitHub Actions CI Pipeline Integration.",
        "Documentation & Fixtures: Complete Readme.md Setup Documentation And Database Population Seeding Script (SeedData.py)."
    ]
    for s in summary_items:
        ps = tf15.add_paragraph()
        ps.text = "•  " + s
        ps.font.size = Pt(14)
        ps.font.color.rgb = TEXT_LIGHT
        ps.space_after = Pt(10)

    output_path = "HabotConnectBackendPresentation.pptx"
    prs.save(output_path)
    print(f"Advanced 15-Slide Presentation Successfully Generated And Saved To: {output_path}")

if __name__ == '__main__':
    BuildAdvancedPresentation()
