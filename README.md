# \# 🛡️ SENTINEL-X

# \### Network Threat Detection and Monitoring System

# 

# SENTINEL-X is a cybersecurity project designed to monitor network activity, detect suspicious traffic, analyze potential threats, and provide security recommendations through an interactive Security Operations Center (SOC) dashboard.

# 

# \## 🚀 Key Features

# 

# \- \*\*Network Monitoring:\*\* Analyze network packet information using Python and Scapy.

# \- \*\*Intrusion Detection System (IDS):\*\* Identify suspicious network activities using detection rules.

# \- \*\*Threat Analysis:\*\* Calculate risk scores and classify threats into HIGH, MEDIUM, and LOW levels.

# \- \*\*Security Event Management:\*\* Store and retrieve security events through the backend API.

# \- \*\*Security Assistant:\*\* Generate threat explanations and defensive recommendations.

# \- \*\*SOC Dashboard:\*\* Visualize security events, threat statistics, and risk distribution.

# 

# \## 🏗️ System Architecture

# 

# ```text

# &#x20;            SENTINEL-X

# &#x20;                 |

# &#x20;       Network Monitoring

# &#x20;                 |

# &#x20;         Packet Analysis

# &#x20;                 |

# &#x20;         Intrusion Detection

# &#x20;                 |

# &#x20;          Threat Analyzer

# &#x20;                 |

# &#x20;         Risk Classification

# &#x20;                 |

# &#x20;       Security Event Database

# &#x20;                 |

# &#x20;       Security Assistant

# &#x20;                 |

# &#x20;         FastAPI Backend

# &#x20;                 |

# &#x20;         Streamlit Dashboard

# &#x20;                 |

# &#x20;          Threat Analytics

# ```

# 

# \## 🛠️ Technologies Used

# 

# | Technology | Purpose |

# |---|---|

# | Python | Core development |

# | FastAPI | Backend REST API |

# | Streamlit | SOC dashboard |

# | Scapy | Network packet analysis |

# | SQLAlchemy | Database integration |

# | Pydantic | Data validation |

# | Plotly | Interactive charts |

# | Pandas | Data analysis |

# | Git \& GitHub | Version control |

# 

# \## 📂 Project Structure

# 

# ```text

# SENTINEL-X/

# │

# ├── app/

# │   ├── main.py

# │   ├── services/

# │   │   ├── network\_monitor.py

# │   │   ├── ids.py

# │   │   ├── threat\_analyzer.py

# │   │   └── security\_assistant.py

# │   │

# │   ├── models/

# │   └── database.py

# │

# ├── dashboard.py

# ├── requirements.txt

# ├── README.md

# └── .gitignore

# ```

# 

# \*Note: Adjust this structure to match the actual files and folders in your repository.\*

# 

# \## ⚙️ Installation and Setup

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/gohelhoney0-hny/SENTINEL-X.git

# ```

# 

# \### 2. Navigate to the project

# 

# ```bash

# cd SENTINEL-X

# ```

# 

# \### 3. Create a virtual environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 4. Activate the environment

# 

# Windows PowerShell:

# 

# ```powershell

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### 5. Install dependencies

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 6. Start the FastAPI backend

# 

# ```bash

# uvicorn app.main:app --reload

# ```

# 

# API documentation:

# 

# http://127.0.0.1:8000/docs

# 

# \### 7. Start the SOC dashboard

# 

# Open another terminal and run:

# 

# ```bash

# streamlit run dashboard.py

# ```

# 

# Dashboard:

# 

# http://localhost:8501

# 

# \## 🔌 API Endpoints

# 

# | Method | Endpoint | Description |

# |---|---|---|

# | GET | `/` | Home |

# | GET | `/health` | Health check |

# | GET | `/monitor/sample` | Monitor sample |

# | GET | `/ids/test` | Test IDS |

# | GET | `/threat/analyze` | Analyze threat |

# | POST | `/events/save` | Save security event |

# | GET | `/events` | Retrieve security events |

# | POST | `/assistant/explain` | Generate security advice |

# 

# \## 📊 Dashboard Features

# 

# \- Total security event statistics

# \- High, medium, and low-risk classification

# \- Threat distribution visualization

# \- Security event history

# \- High-risk event monitoring

# 

# \## 🔐 Security Note

# 

# SENTINEL-X is an educational cybersecurity project. Its detection logic and security recommendations are rule-based and intended for learning and demonstration. It is not a replacement for a production-grade SIEM or enterprise IDS.

# 

# Only monitor networks and systems for which you have authorization.

# 

# \## 🎯 Project Objectives

# 

# \- Understand network traffic monitoring.

# \- Implement basic intrusion detection techniques.

# \- Develop threat scoring and classification logic.

# \- Build REST APIs using FastAPI.

# \- Visualize security events using Streamlit.

# \- Understand practical cybersecurity monitoring workflows.

# 

# \## 👨‍💻 Author

# 

# \*\*Honey Gohel\*\*

# 

# Cybersecurity | Python Development | Network Security

# 

# GitHub: https://github.com/gohelhoney0-hny

# 

# \---

# 

# ⭐ If you find this project interesting, consider giving the repository a star!

