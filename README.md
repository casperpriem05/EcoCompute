# 🌱 EcoCompute: AI Environmental Impact Research

> **Understanding the Environmental Cost of AI Usage**

This research project emerged from a simple question: *"What's the environmental cost of my ChatGPT usage?"* 

Through rigorous analysis of peer-reviewed research and personal usage data, this project calculates the environmental footprint of AI interactions and explores the broader implications for sustainable AI development.

## 🔬 Research Foundation

### Core Energy Metrics
- **Energy per ChatGPT query**: 0.34 Wh (Watt-hours)
  - Source: OpenAI CEO Sam Altman (June 2025) + Microsoft Research validation
  - Based on frontier-scale models (>200B parameters) on H100 infrastructure

### Infrastructure Efficiency
- **PUE (Power Usage Effectiveness)**: 1.16 (Microsoft global average)
- **WUE (Water Usage Effectiveness)**: 0.30 L/kWh (Microsoft global average)
- **Infrastructure**: Microsoft Azure data centers (OpenAI's exclusive provider)

### Research Sources
- 📄 [The Gentle Singularity - Sam Altman](Docs/The%20Gentle%20Singularity%20-%20Sam%20Altman.pdf)
- 📄 [Microsoft AI Energy Use Research](Docs/microsoft%20AI%20energy%20use.pdf)
- 📄 [Microsoft Datacenter Efficiency Metrics](Docs/Measuring%20energy%20and%20water%20efficiency%20for%20Microsoft%20datacenters%20-%20Microsoft%20Datacenters.pdf)

## 📊 Personal Usage Analysis Results

I analyzed my own ChatGPT usage data from when I started using the service. Here are the key findings:

### My Usage Statistics
- **6,290 queries** over my usage period
- **1,669 conversations** analyzed
- **6,218,895 total tokens** processed
- **988.7 average tokens per query** (significantly higher than typical conversational queries)

### Environmental Impact of My Usage
- **2.139 kWh** total energy consumption
- **553 mL** water usage from data center cooling
- **417g CO₂** emissions (based on Netherlands grid intensity: 195 gCO₂/kWh)
- **0.0417 trees/year** needed to offset my carbon footprint

### Scaled Impact Projection

While my individual impact of **0.0417 trees per year** might seem small, the collective impact becomes substantial when scaled to ChatGPT's user base.

Assuming a user base of **700 million** users (as noted in [OpenAI's usage statistics](https://openai.com/index/how-people-are-using-chatgpt/)), if each user had similar usage patterns:

```
700,000,000 users × 0.0417 trees/user/year = 29,190,000 trees per year
```

**29.19 million trees** is roughly equivalent to planting a forest over **62% of New York City's land area** (~1000 hectares) every single year.

This highlights how even small individual footprints can add up significantly across a massive user base.

### Taking Action

As a small step in contributing to offset my footprint, I made a donation to plant 20 trees:

![Tree Planting Donation](Screenshot_OneTreePlanted.png)

## 🛠️ Technical Implementation

This research is implemented through several Python modules that process ChatGPT usage data and calculate environmental impact:

### Core Modules

#### `calculate_queries.py`
- Parses ChatGPT conversation exports from `conversations.json`
- Estimates token usage using the rule of thumb: 1 token ≈ 4 characters
- Calculates comprehensive query statistics and usage patterns

#### `calculate_environmental_impact.py`
- Applies research-based energy consumption models (0.34 Wh per query)
- Calculates water usage from Microsoft's data center efficiency metrics
- Provides detailed environmental impact breakdown with PUE and WUE calculations

#### `Main.ipynb`
- Interactive research notebook containing the complete analysis
- Documents the research methodology and findings
- Includes visualizations and interpretation of results

## 🔮 Future Research Directions

This research provides a foundation for several potential extensions:

- **Multi-AI Service Analysis**: Extending calculations to other AI services (Claude, Gemini, etc.)
- **Real-time Monitoring**: Developing tools for ongoing usage tracking
- **Regional Grid Analysis**: Incorporating real-time carbon intensity data
- **Token-Aware Calculations**: Refining energy estimates based on actual token usage patterns
- **Automated Offsetting**: Exploring integration with environmental organizations

## 🔧 Reproducing the Analysis

### Getting Your ChatGPT Data
1. **Export your data**: Go to [chatgpt.com/#settings/DataControls](https://chatgpt.com/#settings/DataControls)
2. **Download and extract** the ZIP file
3. **Place `conversations.json`** in the project directory

### Running the Analysis
```python
# Calculate your usage statistics
from calculate_queries import calculate_queries, print_query_statistics
from calculate_environmental_impact import calculate_environmental_impact, print_environmental_impact

# Process your conversations.json file
results = calculate_queries("conversations.json")
impact = calculate_environmental_impact(results)

print_query_statistics(results)
print_environmental_impact(impact)
```

### Manual Calculation
```python
# Calculate impact for any number of queries
from calculate_environmental_impact import calculate_environmental_impact

query_stats = {
    'total_queries': 1000,
    'total_tokens_in': 50000,
    'total_tokens_out': 150000
}

impact = calculate_environmental_impact(query_stats)
```

## 🤝 Contributing

This research project welcomes contributions in several areas:

- **Research validation** and additional data sources
- **Methodology improvements** for more accurate calculations
- **Additional AI services** analysis (Claude, Gemini, etc.)
- **Regional grid data** integration for more precise carbon calculations
- **Visualization improvements** for better impact communication

---

*"Understanding the environmental cost of AI usage is the first step toward sustainable AI development."*

**Last updated**: October 2025
