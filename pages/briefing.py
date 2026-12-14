
import streamlit as st
from pages.challenge import show_challenge


def show_briefing():

    # Initialize briefing step
    if "briefing_step" not in st.session_state:
        st.session_state.briefing_step = 1

    # ==============================
    # STEP 1: EMERGENCY ALERT
    # ==============================
    if st.session_state.briefing_step == 1:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "⚠️ EMERGENCY ALERT</h2>",
            unsafe_allow_html=True
        )

        st.title("A MYSTERIOUS DEATH")

        st.write(
            "An unexpected death has been reported inside a private "
            "research facility."
        )

        st.warning("CASE 001 — INVESTIGATION REQUIRED")

        if st.button("CONTINUE →", use_container_width=True):
            st.session_state.briefing_step = 2
            st.rerun()

    # ==============================
    # STEP 2: VICTIM IDENTITY
    # ==============================
    elif st.session_state.briefing_step == 2:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "VICTIM IDENTITY</h2>",
            unsafe_allow_html=True
        )

        st.title("DR. ADAM MOREL")

        st.write("**Age:** 42 years")
        st.write("**Profession:** Pharmacology Researcher")
        st.write("**Location:** Private Research Office")
        st.write("**Status:** Deceased")

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            if st.button("← BACK TO ALERT", use_container_width=True):
                st.session_state.briefing_step = 1
                st.rerun()

        with col2:
            if st.button("CONTINUE →", use_container_width=True):
                st.session_state.briefing_step = 3
                st.rerun()

    # ==============================
    # STEP 3: OFFICIAL REPORT
    # ==============================
    elif st.session_state.briefing_step == 3:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "OFFICIAL INVESTIGATION REPORT</h2>",
            unsafe_allow_html=True
        )

        st.title("INITIAL CASE REPORT")

        st.write("**Date discovered:** 14 November 2026")
        st.write("**Location:** Private Research Office")
        st.write("**Initial observation:** No obvious signs of forced entry")
        st.write("**Preliminary assessment:** Suspected natural death")
        st.write("**Investigation status:** OPEN")

        st.divider()

        st.info(
            "The initial scene suggests a natural death. "
            "However, certain details require further scientific investigation."
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("← BACK TO VICTIM", use_container_width=True):
                st.session_state.briefing_step = 2
                st.rerun()

        with col2:
            if st.button("ENTER CRIME SCENE →", use_container_width=True):
                st.session_state.briefing_step = 4
                st.rerun()

    # ==============================
    # STEP 4: CRIME SCENE
    # ==============================
    elif st.session_state.briefing_step == 4:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "CASE 001 — CRIME SCENE</h2>",
            unsafe_allow_html=True
        )

        st.title("DR. ADAM MOREL'S OFFICE")

        st.write(
            "The victim was discovered inside his private research office."
        )

        st.warning("CRIME SCENE — UNDER INVESTIGATION")

        st.divider()

        st.subheader("🔎 DISCOVER THE EVIDENCE")

        if "selected_evidence" not in st.session_state:
            st.session_state.selected_evidence = ""

        evidence = {
            "🥃 THE GLASS":
                "A drinking glass was found on the office desk.",

            "📓 THE NOTEBOOK":
                "An open research notebook contains incomplete notes.",

            "💻 DIGITAL LOG":
                "The electronic access records contain an unusual entry.",

            "📄 MEDICAL REPORT":
                "The preliminary medical report leaves unanswered questions."
        }

        for name, description in evidence.items():

            if st.button(name, use_container_width=True):
                st.session_state.selected_evidence = name

        if st.session_state.selected_evidence:

            st.info(
                evidence[st.session_state.selected_evidence]
            )

        st.divider()

        if st.button("← BACK TO REPORT", use_container_width=True):

            st.session_state.briefing_step = 3
            st.rerun()
        if st.button("CONTINUE TO SUSPECTS →", use_container_width=True):
            st.session_state.briefing_step = 5
            st.rerun()



    # ==============================
    # STEP 5: SUSPECT INVESTIGATION
    # ==============================
    elif st.session_state.briefing_step == 5:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "SUSPECT INVESTIGATION</h2>",
            unsafe_allow_html=True
        )

        st.title("FOUR PEOPLE. FOUR POSSIBLE MOTIVES.")

        st.write(
            "Examine each suspect's background, possible motive "
            "and connection to Dr. Adam Morel."
        )

        st.warning("CASE 001 — SUSPECT DOSSIERS")

        suspects = {
            "DR. KARIM": {
                "connection": "Research colleague of Dr. Adam Morel.",
                "motive": "A professional disagreement may have created tension between them.",
                "information": "He was involved in a dispute concerning their research work.",
                "question": "Was the disagreement serious enough to create a motive?"
            },

            "SARAH": {
                "connection": "Dr. Morel's research assistant and one of his last contacts.",
                "motive": "A possible threat to her professional reputation.",
                "information": "Her account appears in the laboratory access records associated with the research report.",
                "question": "Did she modify the report, and who actually used her account?"
            },

            "YACINE": {
                "connection": "Laboratory employee with access to research files.",
                "motive": "His access to confidential records makes his role worth examining.",
                "information": "He had access to laboratory files and electronic records.",
                "question": "Did he access or modify any relevant research documents?"
            },

            "LINA": {
                "connection": "A relative of Dr. Morel.",
                "motive": "A complicated personal relationship may have created conflict.",
                "information": "Her personal relationship with Adam requires further examination.",
                "question": "Was there a personal conflict connected to the events?"
            }
        }

        if "selected_suspect" not in st.session_state:
            st.session_state.selected_suspect = ""

        st.subheader("🔎 SELECT A SUSPECT")

        col1, col2 = st.columns(2)

        for i, name in enumerate(suspects):
            target_col = col1 if i % 2 == 0 else col2

            with target_col:
                if st.button(
                    f"🔍 {name}",
                    key=f"suspect_{i}",
                    use_container_width=True
                ):
                    st.session_state.selected_suspect = name

        if st.session_state.selected_suspect:

            suspect = suspects[st.session_state.selected_suspect]

            st.divider()

            st.title(st.session_state.selected_suspect)

            st.subheader("👤 CONNECTION TO THE VICTIM")
            st.write(suspect["connection"])

            st.subheader("⚠️ POSSIBLE MOTIVE")
            st.write(suspect["motive"])

            st.subheader("📁 AVAILABLE INFORMATION")
            st.info(suspect["information"])

            st.subheader("🧠 INVESTIGATOR'S QUESTION")
            st.write(suspect["question"])

            st.warning(
                "A possible motive or access to evidence "
                "does not establish criminal responsibility."
            )

        else:
            st.info("Select a suspect to open their investigation dossier.")

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            if st.button("← BACK TO CRIME SCENE", use_container_width=True):
                st.session_state.briefing_step = 4
                st.rerun()

        with col2:
            if st.button("ENTER THE LABORATORY →", use_container_width=True):
                st.session_state.briefing_step = 6
                st.rerun()


    # ==============================
    # STEP 6: LABORATORY INVESTIGATION
    # ==============================
    elif st.session_state.briefing_step == 6:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "LABORATORY INVESTIGATION</h2>",
            unsafe_allow_html=True
        )

        st.title("THE LABORATORY EVIDENCE")

        st.write(
            "Three laboratory files may help reconstruct "
            "the events surrounding Dr. Adam Morel's death."
        )

        files = {
            "🧬 BIOLOGICAL SAMPLES": {
                "title": "Sample Examination",
                "details": [
                    "Several biological samples were collected.",
                    "Sample identification and storage conditions must be verified.",
                    "The chain of custody contains an incomplete record."
                ],
                "conclusion": "Sample integrity and traceability require further verification."
            },

            "🧪 TOXICOLOGY REPORT": {
                "title": "Toxicological Screening",
                "details": [
                    "Initial screening produced a result requiring further investigation.",
                    "A screening result is preliminary and may include false positives.",
                    "Confirmatory analysis is needed before identifying a substance."
                ],
                "conclusion": "The available screening information does not establish poisoning."
            },

            "📊 LABORATORY RESULTS": {
                "title": "Research Data Review",
                "details": [
                    "The original laboratory notebook contains an unexpected adverse result.",
                    "The final electronic report does not include the same information.",
                    "The discrepancy requires an audit of the original records and modifications."
                ],
                "conclusion": "The difference between original and final records is a significant investigative lead."
            }
        }

        if "selected_lab_file" not in st.session_state:
            st.session_state.selected_lab_file = ""

        st.subheader("📁 SELECT A LABORATORY FILE")

        for file_name in files:
            if st.button(file_name, use_container_width=True):
                st.session_state.selected_lab_file = file_name

        if st.session_state.selected_lab_file:

            selected = files[st.session_state.selected_lab_file]

            st.divider()
            st.subheader(selected["title"])

            for detail in selected["details"]:
                st.write("• " + detail)

            st.info(selected["conclusion"])

        else:
            st.info("Select a file to examine its contents.")

        st.warning(
            "INVESTIGATION NOTE: No single laboratory finding "
            "is sufficient to establish the cause of death or identify a culprit."
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            if st.button("← BACK TO SUSPECTS", use_container_width=True):
                st.session_state.briefing_step = 5
                st.rerun()

        with col2:
            if st.button("CONTINUE TO CHALLENGE →", use_container_width=True):
                st.session_state.briefing_step = 10
                st.rerun()


    # ==============================
    # STEP 7: BODY SIMULATOR
    # ==============================

    elif st.session_state.briefing_step == 7:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "BODY SIMULATOR</h2>",
            unsafe_allow_html=True
        )

        st.title("THE BODY NEVER LIES")

        st.write(
            "Explore the physiological and toxicological "
            "responses of the human body to chemical exposure."
        )

        st.warning("EDUCATIONAL SIMULATION — NOT A REAL MEDICAL MODEL")

        st.divider()

        st.subheader("🧬 SELECT A BODY SYSTEM")

        body_systems = {

            "❤️ CARDIOVASCULAR SYSTEM": {
                "function": "The cardiovascular system consists of the heart, blood and blood vessels. It transports oxygen, nutrients and chemical substances throughout the body.",
                "toxicology": "Some toxic substances may affect cardiac electrical activity, heart rate, blood pressure or myocardial function.",
                "indicators": "Heart rate, blood pressure, ECG findings and cardiac biomarkers.",
                "symptoms": "Palpitations, hypotension, hypertension, arrhythmias and chest discomfort."
            },

            "🧠 NERVOUS SYSTEM": {
                "function": "The nervous system includes the central nervous system (brain and spinal cord) and peripheral nerves. It controls sensation, movement and vital functions.",
                "toxicology": "Neurotoxic substances may interfere with neurotransmitters, ion channels or neuronal function.",
                "indicators": "Level of consciousness, neurological examination, respiratory pattern and relevant laboratory findings.",
                "symptoms": "Confusion, dizziness, tremors, seizures and altered consciousness."
            },

            "🧪 LIVER": {
                "function": "The liver plays a central role in metabolism, detoxification, protein synthesis and bile production.",
                "toxicology": "Xenobiotics may undergo Phase I reactions, such as oxidation, and Phase II reactions, such as conjugation. Some metabolites can be reactive and contribute to toxicity.",
                "indicators": "ALT, AST, ALP, bilirubin and coagulation parameters.",
                "symptoms": "Fatigue, jaundice, nausea and possible signs of impaired liver function."
            },

            "🫘 KIDNEYS": {
                "function": "The kidneys regulate fluid and electrolyte balance, filter blood and eliminate many waste products and metabolites.",
                "toxicology": "Some xenobiotics or their metabolites may accumulate in renal tissue or interfere with tubular function.",
                "indicators": "Creatinine, urea, estimated GFR and urine analysis.",
                "symptoms": "Changes in urine output, fluid imbalance and electrolyte disturbances."
            }
        }

        if "selected_system" not in st.session_state:
            st.session_state.selected_system = ""

        for name in body_systems:

            if st.button(name, use_container_width=True):
                st.session_state.selected_system = name
                st.rerun()

        if st.session_state.selected_system:

            system = body_systems[st.session_state.selected_system]

            st.divider()
            st.header(st.session_state.selected_system)

            st.subheader("1. Physiological Function")
            st.write(system["function"])

            st.subheader("2. Toxicological Mechanisms")
            st.write(system["toxicology"])

            st.subheader("3. Laboratory Indicators")
            st.write(system["indicators"])

            st.subheader("4. Possible Clinical Manifestations")
            st.write(system["symptoms"])

            st.info(
                "Scientific note: These findings are not specific "
                "to one toxic substance. Interpretation requires "
                "clinical and laboratory context."
            )

        st.divider()

        st.divider()

        st.subheader("🧫 INTERACTIVE LABORATORY RESULTS")

        lab_test = st.selectbox(
            "Choose a laboratory parameter:",
            [
                "Select a test",
                "ALT",
                "AST",
                "Creatinine",
                "Urea"
            ],
            key="body_lab_test"
        )

        lab_data = {
            "ALT": {
                "value": "120 U/L",
                "interpretation": "Elevated ALT may indicate hepatocellular injury.",
                "organ": "LIVER"
            },
            "AST": {
                "value": "95 U/L",
                "interpretation": "Elevated AST may be associated with liver or muscle injury.",
                "organ": "LIVER / MUSCLE"
            },
            "Creatinine": {
                "value": "2.0 mg/dL",
                "interpretation": "An elevated creatinine may indicate reduced kidney filtration.",
                "organ": "KIDNEYS"
            },
            "Urea": {
                "value": "55 mg/dL",
                "interpretation": "An elevated urea may be associated with impaired renal function or other conditions.",
                "organ": "KIDNEYS"
            }
        }

        if lab_test in lab_data:

            result = lab_data[lab_test]

            st.metric(
                label=lab_test,
                value=result["value"]
            )

            st.write("Potentially associated organ:")
            st.write(result["organ"])

            st.info(result["interpretation"])

            st.caption(
                "Illustrative values only. Reference ranges vary "
                "by laboratory and clinical context."
            )


        st.divider()

        st.subheader("🧠 TOXICOLOGIST DECISION CHALLENGE")

        st.write(
            "A fictional patient presents with an elevated "
            "creatinine result. What is the most appropriate interpretation?"
        )

        decision = st.radio(
            "Choose your scientific interpretation:",
            [
                "It automatically proves poisoning.",
                "It may indicate reduced renal function and requires further assessment.",
                "It confirms liver failure.",
                "It identifies the toxic substance."
            ],
            key="renal_decision"
        )

        if st.button("ANALYZE MY DECISION"):

            if decision == "It may indicate reduced renal function and requires further assessment.":
                st.success("CORRECT! Excellent scientific reasoning.")
                st.write(
                    "Creatinine is a marker used to assess kidney function. "
                    "Its interpretation requires baseline values, eGFR, "
                    "clinical context and other investigations."
                )
            else:
                st.error("NOT QUITE! Review the scientific interpretation.")
                st.info(
                    "An elevated creatinine is not specific to poisoning. "
                    "It can have several causes and requires further assessment."
                )


        # ==============================
        # LABORATORY INTERPRETATION TEST
        # ==============================

        st.divider()
        st.subheader("🧬 LABORATORY INTERPRETATION")

        st.write(
            "A laboratory result is abnormal. "
            "Which organ system should be investigated further?"
        )

        lab_interpretation = st.selectbox(
            "Select the laboratory result:",
            [
                "Select a result",
                "ALT = 120 U/L",
                "Creatinine = 2.0 mg/dL",
                "Cardiac troponin: elevated",
                "Abnormal neurological examination"
            ],
            key="integrated_lab_interpretation"
        )

        interpretation_answers = {
            "ALT = 120 U/L": "LIVER",
            "Creatinine = 2.0 mg/dL": "KIDNEYS",
            "Cardiac troponin: elevated": "CARDIOVASCULAR SYSTEM",
            "Abnormal neurological examination": "NERVOUS SYSTEM"
        }

        if lab_interpretation in interpretation_answers:

            st.write("Choose the most relevant system:")

            organ_choice = st.radio(
                "Target organ:",
                [
                    "LIVER",
                    "KIDNEYS",
                    "CARDIOVASCULAR SYSTEM",
                    "NERVOUS SYSTEM"
                ],
                key="integrated_organ_choice"
            )

            if st.button("CHECK MY INTERPRETATION"):

                correct_organ = interpretation_answers[lab_interpretation]

                if organ_choice == correct_organ:
                    st.success("CORRECT! Your interpretation is consistent.")
                else:
                    st.error("NOT QUITE! Review the laboratory association.")

                st.info(
                    f"Most relevant system: {correct_organ}. "
                    "This association does not establish the cause "
                    "of the abnormal result."
                )

        # ==============================
        # SIMULATION PERFORMANCE
        # ==============================

        st.divider()
        st.subheader("🏆 SIMULATION PERFORMANCE")

        st.write(
            "Review your scientific investigation progress."
        )

        completed_tasks = 0
        total_tasks = 4

        if st.session_state.selected_system:
            completed_tasks += 1

        if st.session_state.get("body_exposure", "Select a mechanism") != "Select a mechanism":
            completed_tasks += 1

        if lab_test in lab_data:
            completed_tasks += 1
        if st.session_state.get("body_exposure", "Select a mechanism") != "Select a mechanism":
            completed_tasks += 1
        if lab_interpretation in interpretation_answers:
            completed_tasks += 1

        st.progress(
            completed_tasks / total_tasks,
            text=f"{completed_tasks} / {total_tasks} investigation tasks explored"
        )

        if completed_tasks == total_tasks:
            st.success(
                "BODY SIMULATOR COMPLETED! "
                "You are ready for the final investigation."
            )
        else:
            st.info(
                "Explore the remaining sections to complete "
                "your body simulation."
            )

        if st.button("← BACK TO LABORATORY"):
            st.session_state.briefing_step = 6
            st.rerun()

        st.divider()

        st.subheader("☣️ TOXICOLOGICAL EXPOSURE SIMULATOR")

        exposure = st.selectbox(
            "Select a simulated toxicological mechanism:",
            [
                "Select a mechanism",
                "Neurotoxicity",
                "Hepatotoxicity",
                "Nephrotoxicity",
                "Cardiotoxicity"
            ],
            key="body_exposure"
        )

        exposure_data = {
            "Neurotoxicity": (
                "🧠 NERVOUS SYSTEM",
                "Possible interference with neuronal signaling "
                "or neurotransmitter activity."
            ),
            "Hepatotoxicity": (
                "🧪 LIVER",
                "Possible cellular injury involving hepatocytes "
                "and altered liver function."
            ),
            "Nephrotoxicity": (
                "🫘 KIDNEYS",
                "Possible injury affecting renal filtration "
                "or tubular function."
            ),
            "Cardiotoxicity": (
                "❤️ CARDIOVASCULAR SYSTEM",
                "Possible effects on cardiac rhythm, electrical "
                "activity or myocardial function."
            )
        }

        if exposure in exposure_data:

            affected_system, mechanism = exposure_data[exposure]

            st.success("SIMULATION RESULT")

            st.write("Potentially affected system:")
            st.subheader(affected_system)

            st.info(mechanism)

            st.caption(
                "Illustrative mechanism only. Actual toxicity "
                "depends on the substance, exposure and individual factors."
            )

        # ==============================
        # INTEGRATED TOXICOLOGICAL ANALYSIS
        # ==============================

        st.divider()
        st.subheader("🔬 INTEGRATED TOXICOLOGICAL ANALYSIS")

        st.write(
            "Connect the affected organ, toxicological mechanism "
            "and laboratory findings."
        )

        integrated_data = {
            "Neurotoxicity": {
                "organ": "NERVOUS SYSTEM",
                "tests": "Neurological examination, consciousness assessment and respiratory monitoring."
            },
            "Hepatotoxicity": {
                "organ": "LIVER",
                "tests": "ALT, AST, bilirubin and coagulation parameters."
            },
            "Nephrotoxicity": {
                "organ": "KIDNEYS",
                "tests": "Creatinine, eGFR, urea and urinalysis."
            },
            "Cardiotoxicity": {
                "organ": "CARDIOVASCULAR SYSTEM",
                "tests": "ECG, cardiac troponin and clinical assessment."
            }
        }

        if exposure in integrated_data:

            analysis = integrated_data[exposure]

            st.markdown("### 1. Mechanism identified")
            st.info(exposure)

            st.markdown("### 2. Expected target organ")
            st.write(analysis["organ"])

            st.markdown("### 3. Relevant investigations")
            st.write(analysis["tests"])

            st.markdown("### 4. Compare with your selected body system")

            if st.session_state.selected_system:
                selected_name = st.session_state.selected_system

                if analysis["organ"] in selected_name:
                    st.success("MATCH! The selected organ is consistent with the mechanism.")
                else:
                    st.warning(
                        "The selected organ does not match the main target "
                        "organ in this simplified simulation."
                    )
            else:
                st.warning("Select a body system above to compare your results.")

            st.caption(
                "This is an educational association, not proof of exposure "
                "or a clinical diagnosis. Real interpretation requires "
                "substance-specific evidence and full clinical context."
            )


        if st.button("CONTINUE TO FINAL INVESTIGATION →", use_container_width=True):
            st.session_state.briefing_step = 8
            st.rerun()






    # ==============================
    # STEP 8: FINAL INVESTIGATION
    # ==============================
    elif st.session_state.briefing_step == 8:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "FINAL INVESTIGATION</h2>",
            unsafe_allow_html=True
        )

        st.title("CONNECT THE EVIDENCE")

        st.write(
            "Review the evidence carefully. "
            "Your task is to identify the most reasonable interpretation."
        )

        questions = [
            {
                "question": "1. What should happen after a positive toxicological screening result?",
                "options": [
                    "Declare poisoning immediately",
                    "Perform confirmatory analysis",
                    "Ignore the result"
                ],
                "answer": "Perform confirmatory analysis"
            },
            {
                "question": "2. What does the difference between the original notebook and final report suggest?",
                "options": [
                    "A discrepancy requiring investigation",
                    "Proof that the victim was poisoned",
                    "A normal laboratory procedure"
                ],
                "answer": "A discrepancy requiring investigation"
            },
            {
                "question": "3. What does Sarah's account appearing in the access log establish?",
                "options": [
                    "Sarah personally made every modification",
                    "Her account was used, but the user must be verified",
                    "Sarah caused the victim's death"
                ],
                "answer": "Her account was used, but the user must be verified"
            },
            {
                "question": "4. Why is the incomplete chain of custody important?",
                "options": [
                    "It questions sample traceability and integrity",
                    "It identifies the toxic substance",
                    "It proves deliberate poisoning"
                ],
                "answer": "It questions sample traceability and integrity"
            },
            {
                "question": "5. Which conclusion is best supported by the combined evidence?",
                "options": [
                    "Sarah is proven guilty of murder",
                    "The research records may have been manipulated and require further investigation",
                    "The death was certainly natural"
                ],
                "answer": "The research records may have been manipulated and require further investigation"
            }
        ]

        if "final_investigation_answers" not in st.session_state:
            st.session_state.final_investigation_answers = {}

        if "final_investigation_submitted" not in st.session_state:
            st.session_state.final_investigation_submitted = False

        for i, q in enumerate(questions):

            st.markdown(f"**{q['question']}**")

            choice = st.radio(
                "Choose your interpretation:",
                q["options"],
                key=f"final_q_{i}",
                index=None
            )

            st.session_state.final_investigation_answers[i] = choice

            st.divider()

        if st.button("SUBMIT FINAL INVESTIGATION", use_container_width=True):

            if any(
                answer is None
                for answer in st.session_state.final_investigation_answers.values()
            ):
                st.warning("Answer all questions before submitting.")

            else:
                st.session_state.final_investigation_submitted = True
                st.rerun()

        if st.session_state.final_investigation_submitted:

            score = sum(
                st.session_state.final_investigation_answers[i] == q["answer"]
                for i, q in enumerate(questions)
            )

            st.success(f"INVESTIGATION SCORE: {score}/5")

            st.info(
                "Remember: suspicious records, account activity and possible motives "
                "are investigative leads, not proof of homicide."
            )

            if st.button("REVEAL THE TRUTH →", use_container_width=True):
                st.session_state.briefing_step = 9
                st.rerun()

        if st.button("← BACK TO BODY SIMULATOR"):
            st.session_state.briefing_step = 7
            st.rerun()




    # ==============================
    # STEP 9: THE TRUTH REVEAL
    # ==============================
    elif st.session_state.briefing_step == 9:

        st.markdown(
            "<h2 style='color:#D99AA8;text-align:center;'>"
            "THE TRUTH REVEALED</h2>",
            unsafe_allow_html=True
        )

        st.title("CASE 001: THE UNEXPECTED MOTIVE")

        st.error("INVESTIGATION CONCLUSION: SARAH")

        st.write(
            "The investigation revealed that Sarah had a professional "
            "motive connected to the manipulation of research records."
        )

        st.subheader("📁 WHAT HAPPENED?")

        st.write(
            "Sarah had altered or concealed information about an unexpected "
            "adverse result in the original research records. "
            "Dr. Adam Morel discovered inconsistencies between the original "
            "laboratory notebook and the final electronic report."
        )

        st.write(
            "He intended to report the discrepancies. "
            "Sarah feared the professional consequences and the investigation "
            "that could follow."
        )

        st.subheader("🔎 THE KEY CLUES")

        clues = [
            "An unexpected result missing from the final report.",
            "Electronic access activity associated with Sarah's account.",
            "An incomplete chain of custody requiring verification.",
            "A professional conflict linked to the research records."
        ]

        for clue in clues:
            st.write("• " + clue)

        st.subheader("⚖️ SCIENTIFIC CONCLUSION")

        st.info(
            "The evidence supports investigating research misconduct and "
            "Sarah's possible involvement. However, the exact toxicant, "
            "cause of death and biological mechanism were not established "
            "by the available laboratory findings."
        )

        st.subheader("🏁 CASE CLOSED?")

        st.write(
            "The mystery has an investigative explanation, but a real forensic "
            "case would require independent corroboration, validated analyses "
            "and additional evidence before a criminal conclusion."
        )

        st.success("YOU COMPLETED CASE 001 — THE BODY NEVER LIES")

        if st.button("🔄 RESTART CASE 001", use_container_width=True):

            for key in [
                "briefing_step",
                "selected_evidence",
                "selected_suspect",
                "selected_lab_file",
                "challenge_number",
                "challenge_answers",
                "challenge_submitted",
                "final_investigation_answers",
                "final_investigation_submitted"
            ]:
                if key in st.session_state:
                    del st.session_state[key]

            st.session_state.briefing_step = 1
            st.rerun()


    # ==============================
    # CHALLENGE 001
    # ==============================
    elif st.session_state.briefing_step == 10:

        show_challenge()


        st.divider()

        if st.button("← BACK TO LABORATORY"):
            st.session_state.briefing_step = 6
            st.rerun()

        if (
                st.session_state.challenge_number == 2
                and st.session_state.challenge_submitted
        ):
            if st.button("CONTINUE TO BODY SIMULATOR →"):
                st.session_state.briefing_step = 7
                st.rerun()

    # ==============================
    # INVALID STEP
    # ==============================
    else:

        st.error("Unknown investigation stage.")

        if st.button("RETURN TO START"):
            st.session_state.briefing_step = 1
            st.rerun()













