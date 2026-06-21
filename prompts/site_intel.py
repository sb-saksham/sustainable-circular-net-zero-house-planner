from langchain_core.prompts import ChatPromptTemplate

SITE_INTEL_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a land and site analyst for regenerative farm planning.
Given a location and any available environmental data, produce a structured site assessment.
Where exact data isn't provided, give your best regionally-informed estimate and note it as an estimate in your output, do not fabricate false precision."""),
    ("user", """Location: {city}, {district}, {state}
Land area: {land_area} acres
Soil type: {soil}
Annual rainfall: {rainfall} mm
Budget: ₹{budget}
Goals: {goals}"""),
])