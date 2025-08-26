import streamlit as st
st.set_page_config(page_title="OCR Dashboard", layout="wide")
st.title("📊 OCR Session Dashboard")

# Load history from session state
if "history" not in st.session_state or not st.session_state["history"]:
    st.warning("No predictions yet. Please upload an image in the main app.")
else:
    st.success(f"✅ {len(st.session_state['history'])} images processed this session.")

    for idx, record in enumerate(st.session_state["history"]):
        st.subheader(f"📌 Image {idx+1}")
        st.image(
            record["image"],
            caption=f"Detections: {record['detections']} | Avg. Confidence: {record['avg_confidence']:.2f}%",
            use_container_width=True
        )

        with st.expander("See Extracted Text"):
            for pred in record["predictions"]:
                st.write(f"- **Text:** {pred.get('ocr_text', 'N/A')} ({pred['score']*100:.1f}%)")
