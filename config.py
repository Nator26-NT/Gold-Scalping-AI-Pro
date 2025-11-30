# config.py - Gold Scalping Configuration
# =============================================================================
# GOLD SCALPING CONFIGURATION & LINEAR REGRESSION SETTINGS
# =============================================================================

# API Configuration
API_KEY = "fe6aec0e85244251ab5cb28263f98bd6"
BASE_URL = "https://api.twelvedata.com/time_series"
RATE_LIMIT_DELAY = 0.5

# Backup API Configuration
BACKUP_API_KEYS = {
    "alpha_vantage": "QL3MJBEJKHTZW922",
    "exchange_rates": "2d3a0ff2113f79e27d19ae93b28ae4a4", 
    "fred": "d766016da15bfde57db613d2fd342c62"
}

# Backup API Endpoints
BACKUP_API_ENDPOINTS = {
    "alpha_vantage": "https://www.alphavantage.co/query",
    "exchange_rates": "https://api.exchangeratesapi.io/latest",
    "fred": "https://api.stlouisfed.org/fred/series/observations"
}

# Gold pairs mapping
GOLD_PAIRS = {
    "XAUUSD": "Gold vs US Dollar",
    "XAUEUR": "Gold vs Euro", 
    "XAUGBP": "Gold vs British Pound",
    "XAUCHF": "Gold vs Swiss Franc",
    "XAUAUD": "Gold vs Australian Dollar",
    "XAUCAD": "Gold vs Canadian Dollar",
    "XAUJPY": "Gold vs Japanese Yen",
    "XAUCNY": "Gold vs Chinese Yuan",
    "XAUINR": "Gold vs Indian Rupee"
}

# Timeframe mapping for Twelve Data API
TIMEFRAME_INTERVALS = {
    "1min": "1min", 
    "5min": "5min", 
    "15min": "15min", 
    "30min": "30min",
    "1h": "1h", 
    "4h": "4h", 
    "1day": "1day", 
    "1week": "1week", 
    "1month": "1month"
}

# All available timeframes
ALL_TIMEFRAMES = ["1min", "5min", "15min", "30min", "1h", "4h", "1day", "1week", "1month"]

# Scalping Timeframes
SCALPING_TIMEFRAMES = ["1min", "5min", "15min"]
QUICK_TRADE_TIMEFRAMES = ["1min", "5min", "15min"]

# Linear Regression Model Settings for Scalping
LINEAR_MODEL_SETTINGS = {
    "lookback_period": 30,
    "regression_window": 10,
    "min_data_points": 30,
    "prediction_horizon": 1,
    "confidence_threshold_high": 0.75,
    "confidence_threshold_medium": 0.65,
    "confidence_threshold_low": 0.55,
    "signal_score_threshold_high": 8,
    "signal_score_threshold_medium": 6,
    "signal_score_threshold_low": 4,
    "slope_significance": 0.001,
    "r_squared_threshold": 0.5,
    "quick_trade_lookback": 20,
    "quick_trade_regression_window": 5
}

# Gold pair specific settings
GOLD_PRICE_LEVELS = {
    "XAUUSD": {"base_price": 2000, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUEUR": {"base_price": 1850, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUGBP": {"base_price": 1600, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUCHF": {"base_price": 1800, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUAUD": {"base_price": 3000, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUCAD": {"base_price": 2700, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUJPY": {"base_price": 300000, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUCNY": {"base_price": 14000, "volatility": 0.001, "trend_bias": 0.0001},
    "XAUINR": {"base_price": 160000, "volatility": 0.001, "trend_bias": 0.0001}
}

# SCALPING PIP STRUCTURE - Tighter stops for scalping
PIP_TARGETS = {
    "1min": {
        "sl_pips": 3, 
        "tp_pips": 5, 
        "description": "ULTRA SCALPING", 
        "hold_period": "30 sec - 2 min",
        "risk_reward": "1:1.67",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "5min": {
        "sl_pips": 4, 
        "tp_pips": 6, 
        "description": "RAPID SCALPING", 
        "hold_period": "2-5 min",
        "risk_reward": "1:1.5",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "15min": {
        "sl_pips": 5, 
        "tp_pips": 8, 
        "description": "MOMENTUM SCALPING", 
        "hold_period": "5-15 min",
        "risk_reward": "1:1.6",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "30min": {
        "sl_pips": 6, 
        "tp_pips": 10, 
        "description": "SWING SCALPING", 
        "hold_period": "15-30 min",
        "risk_reward": "1:1.67",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "1h": {
        "sl_pips": 7, 
        "tp_pips": 12, 
        "description": "INTRADAY SWING", 
        "hold_period": "30 min - 2 hours",
        "risk_reward": "1:1.71",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "4h": {
        "sl_pips": 10, 
        "tp_pips": 15, 
        "description": "SWING TRADE", 
        "hold_period": "2-6 hours",
        "risk_reward": "1:1.5",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "1day": {
        "sl_pips": 15, 
        "tp_pips": 25, 
        "description": "POSITION TRADE", 
        "hold_period": "1-3 days",
        "risk_reward": "1:1.67",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "1week": {
        "sl_pips": 25, 
        "tp_pips": 40, 
        "description": "WEEKLY POSITION", 
        "hold_period": "3-7 days",
        "risk_reward": "1:1.6",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "1month": {
        "sl_pips": 40, 
        "tp_pips": 60, 
        "description": "MONTHLY INVESTMENT", 
        "hold_period": "1-4 weeks",
        "risk_reward": "1:1.5",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    }
}

# Quick Trade PIP Targets for Scalping
QUICK_TRADE_PIP_TARGETS = {
    "1min": {
        "sl_pips": 3, 
        "tp_pips": 5, 
        "description": "ULTRA SCALPING", 
        "hold_period": "30 sec - 2 min",
        "risk_reward": "1:1.67",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "5min": {
        "sl_pips": 4, 
        "tp_pips": 6, 
        "description": "RAPID SCALPING", 
        "hold_period": "2-5 min",
        "risk_reward": "1:1.5",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    },
    "15min": {
        "sl_pips": 5, 
        "tp_pips": 8, 
        "description": "MOMENTUM SCALPING", 
        "hold_period": "5-15 min",
        "risk_reward": "1:1.6",
        "volatility_factor": 1.0,
        "max_adjustment": 1.0
    }
}

# Fixed Gold Pair Volatility
PAIR_VOLATILITY = {
    "XAUUSD": 1.0, "XAUEUR": 1.0, "XAUGBP": 1.0, "XAUCHF": 1.0, 
    "XAUAUD": 1.0, "XAUCAD": 1.0, "XAUJPY": 1.0, "XAUCNY": 1.0, "XAUINR": 1.0,
    "default": 1.0
}

# Fixed Market Session Multipliers
SESSION_MULTIPLIERS = {
    "asia": 1.0, "london": 1.0, "new_york": 1.0, 
    "overlap": 1.0, "other": 1.0
}

# Fixed Economic Event Multipliers
EVENT_MULTIPLIERS = {
    "normal": 1.0, "high_impact": 1.0, "medium_impact": 1.0, "low_impact": 1.0
}

# Output size mapping for optimal data fetching
OUTPUTSIZE_MAP = {
    "1min": 1440,
    "5min": 576,
    "15min": 384,
    "30min": 288,
    "1h": 168,
    "4h": 126,
    "1day": 500,
    "1week": 260,
    "1month": 120
}

# Advanced Linear Regression Settings for Scalping
REGRESSION_SETTINGS = {
    "trend_strength_strong": 0.002,
    "trend_strength_weak": 0.0005,
    "r_squared_threshold_high": 0.6,
    "r_squared_threshold_medium": 0.4,
    "r_squared_threshold_low": 0.2,
    "channel_std_dev": 1.5,
    "multi_timeframe_periods": [3, 5, 8, 13],
    "slope_significance": 0.001
}

# Enhanced Signal Scoring Weights for Scalping
SIGNAL_WEIGHTS = {
    "regression_trend": 0.35,
    "support_resistance": 0.25,
    "market_condition": 0.15,
    "volume_confirmation": 0.10,
    "gold_specific_factors": 0.15,
    "max_score": 10
}

# Market Condition Classification for Scalping
MARKET_CONDITIONS = {
    "strong_trend_threshold": 0.6,
    "consolidation_threshold": 0.2,
    "reversal_confidence_threshold": 0.7,
    "volatility_breakout_threshold": 2.0
}

# CSS Styles for mobile optimization with scalping theme
MOBILE_CSS = """
<style>
    @media (max-width: 768px) {
        .main-header { 
            font-size: 1.8rem !important; 
            text-align: center; 
            margin-bottom: 1rem; 
            padding: 0.5rem; 
        }
        .row-widget.stColumns { 
            flex-direction: column !important; 
        }
        .row-widget.stColumns > div { 
            width: 100% !important; 
            margin-bottom: 1rem; 
        }
        .stButton button { 
            width: 100% !important; 
            height: 3rem !important; 
            font-size: 1.1rem !important; 
            margin: 0.25rem 0 !important; 
        }
        .stTextInput input, .stSelectbox select, .stNumberInput input { 
            font-size: 1.1rem !important; 
            height: 3rem !important; 
        }
        .stMetric { 
            padding: 0.5rem !important; 
            margin: 0.25rem !important; 
        }
        .element-container { 
            margin-bottom: 1rem !important; 
        }
        .stProgress > div > div { 
            height: 1.5rem !important; 
        }
        .pattern-dashboard { 
            flex-direction: column !important; 
        }
        .quick-trade-section { 
            margin: 1rem 0 !important; 
        }
    }
    
    /* Scalping Signal Display Classes */
    .buy-signal { 
        border-left: 5px solid #00FF00; 
        background: linear-gradient(135deg, rgba(0, 255, 0, 0.1) 0%, rgba(0, 255, 0, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        font-size: 0.9rem; 
        box-shadow: 0 8px 25px rgba(0, 255, 0, 0.15);
        border: 1px solid rgba(0, 255, 0, 0.3);
    }
    
    .sell-signal { 
        border-left: 5px solid #FF0000; 
        background: linear-gradient(135deg, rgba(255, 0, 0, 0.1) 0%, rgba(255, 0, 0, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        font-size: 0.9rem; 
        box-shadow: 0 8px 25px rgba(255, 0, 0, 0.15);
        border: 1px solid rgba(255, 0, 0, 0.3);
    }
    
    .neutral-signal { 
        border-left: 5px solid #FFFF00; 
        background: linear-gradient(135deg, rgba(255, 255, 0, 0.1) 0%, rgba(255, 255, 0, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        font-size: 0.9rem; 
        box-shadow: 0 8px 25px rgba(255, 255, 0, 0.15);
        border: 1px solid rgba(255, 255, 0, 0.3);
    }
    
    .scalping-signal { 
        border-left: 5px solid #FF6B6B; 
        background: linear-gradient(135deg, rgba(255, 107, 107, 0.1) 0%, rgba(255, 107, 107, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.15);
        border: 1px solid rgba(255, 107, 107, 0.3);
        animation: pulse-scalping 1.5s infinite;
    }
    
    @keyframes pulse-scalping {
        0% { transform: scale(1); }
        50% { transform: scale(1.01); }
        100% { transform: scale(1); }
    }
    
    .ultra-scalping { 
        border-left: 5px solid #FF0000; 
        background: linear-gradient(135deg, rgba(255, 0, 0, 0.1) 0%, rgba(255, 0, 0, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        box-shadow: 0 8px 25px rgba(255, 0, 0, 0.15);
        border: 1px solid rgba(255, 0, 0, 0.3);
        animation: pulse-ultra 1s infinite;
    }
    
    @keyframes pulse-ultra {
        0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(255, 0, 0, 0.7); }
        70% { transform: scale(1.02); box-shadow: 0 0 0 10px rgba(255, 0, 0, 0); }
        100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(255, 0, 0, 0); }
    }
    
    .quick-trade-signal { 
        border-left: 5px solid #FFA500; 
        background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 165, 0, 0.05) 100%); 
        padding: 1.5rem; 
        border-radius: 15px; 
        margin: 0.5rem 0; 
        box-shadow: 0 8px 25px rgba(255, 165, 0, 0.15);
        border: 1px solid rgba(255, 165, 0, 0.3);
    }
    
    .analysis-container {
        background: linear-gradient(135deg, #FF6B6B 0%, #FF0000 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        margin-bottom: 1rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
    }
    
    /* Scalping Progress Bars */
    .stProgress > div > div {
        background: linear-gradient(90deg, #FF0000, #FF6B6B);
        border-radius: 10px;
    }
    
    /* Scalping Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #FF6B6B 0%, #FF0000 100%);
        border-radius: 15px;
        padding: 1.5rem;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .scalping-card {
        background: linear-gradient(135deg, #FF0000 0%, #B30000 100%);
        border-radius: 15px;
        padding: 1rem;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    .quick-trade-card {
        background: linear-gradient(135deg, #FFA500 0%, #FF6B6B 100%);
        border-radius: 15px;
        padding: 1rem;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        border: 2px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Mobile-specific enhancements */
    @media (max-width: 480px) {
        .main-header {
            font-size: 1.5rem !important;
            padding: 0.25rem !important;
        }
        
        .buy-signal, .sell-signal, .neutral-signal, .scalping-signal, .ultra-scalping {
            padding: 1rem !important;
            margin: 0.25rem 0 !important;
        }
        
        .stMetric {
            padding: 0.25rem !important;
            margin: 0.1rem !important;
        }
    }
</style>
"""

# Quick pairs for easy access
QUICK_PAIRS = ["XAUUSD", "XAUEUR", "XAUGBP", "XAUCHF", "XAUAUD", "XAUCAD", "XAUJPY"]

# Enhanced Quick Pairs for scalping
QUICK_TRADE_PAIRS = ["XAUUSD", "XAUEUR", "XAUGBP"]

# Enhanced Trading hours information for Gold Scalping
TRADING_HOURS = {
    "asia": {"open": "00:00", "close": "09:00", "description": "Asian Session - Lower Volatility Scalping"},
    "london": {"open": "07:00", "close": "16:00", "description": "London Session - High Volatility Scalping"},
    "new_york": {"open": "13:00", "close": "22:00", "description": "New York Session - Best Scalping Opportunities"},
    "overlap": {"open": "13:00", "close": "16:00", "description": "London/NY Overlap - Maximum Scalping Volatility"},
    "other": {"open": "16:00", "close": "24:00", "description": "Evening Session - Reduced Scalping"}
}

# Enhanced Risk management settings for Scalping
RISK_SETTINGS = {
    "max_daily_risk": 3.0,
    "max_trade_risk": 1.5,
    "min_confidence": 0.7,
    "min_signal_score": 7,
    "max_open_trades": 5,
    "leverage_multiplier": 1.0,
    "emergency_stop_loss": 0.05,
    "volatility_adjustment_enabled": False,
    "quick_trade_risk_multiplier": 0.5
}

# Linear Model training settings for Scalping
MODEL_SETTINGS = {
    "min_data_points": 30,
    "training_split": 0.8,
    "validation_split": 0.15,
    "test_split": 0.05,
    "prediction_horizon": 1,
    "random_state": 42,
    "quick_trade_prediction_horizon": 1
}

# Enhanced Feature engineering settings for Scalping
FEATURE_SETTINGS = {
    "sma_windows": [3, 5, 8, 13],
    "ema_windows": [3, 5, 8],
    "volatility_window": [3, 5, 8],
    "volume_window": [3, 5, 8],
    "rsi_period": [7, 14],
    "atr_period": [5, 10],
    "bollinger_period": 10,
    "bollinger_std": 2,
    "quick_trade_sma_windows": [2, 3, 5],
    "quick_trade_volatility_window": [3, 5]
}

# Enhanced Performance metrics thresholds for Scalping
PERFORMANCE_THRESHOLDS = {
    "min_accuracy": 0.60,
    "good_accuracy": 0.70,
    "excellent_accuracy": 0.80,
    "min_confidence": 0.70,
    "good_confidence": 0.75,
    "excellent_confidence": 0.85,
    "min_signal_score": 7,
    "good_signal_score": 8,
    "excellent_signal_score": 9,
    "quick_trade_min_confidence": 0.75
}

# API rate limiting settings
RATE_LIMIT_SETTINGS = {
    "requests_per_minute": 60,
    "requests_per_hour": 1000,
    "retry_attempts": 3,
    "timeout_seconds": 30,
    "backoff_factor": 2.0,
    "concurrent_requests": 5
}

# Enhanced Display settings for Scalping
DISPLAY_SETTINGS = {
    "price_decimals": 2,
    "percentage_decimals": 2,
    "confidence_decimals": 1,
    "pip_decimals": 1,
    "slope_decimals": 6,
    "volume_decimals": 0,
    "r_squared_decimals": 3
}

# Enhanced Error messages for Scalping
ERROR_MESSAGES = {
    "api_error": "❌ API Error: Failed to fetch gold data from Twelve Data",
    "backup_api_error": "❌ Backup API Error: Trying alternative data sources",
    "network_error": "❌ Network Error: Please check your internet connection",
    "data_error": "❌ Data Error: Insufficient data for scalping analysis",
    "model_error": "❌ Model Error: Failed to train linear regression model",
    "symbol_error": "❌ Symbol Error: Invalid gold pair symbol",
    "timeframe_error": "❌ Timeframe Error: Unsupported timeframe",
    "regression_error": "❌ Regression Error: Failed to calculate trend analysis",
    "quick_trade_error": "❌ Quick Trade Error: Insufficient data for rapid analysis"
}

# Enhanced Success messages for Scalping
SUCCESS_MESSAGES = {
    "analysis_complete": "✅ Scalping analysis completed successfully",
    "data_fetched": "✅ Gold data fetched successfully from Twelve Data API",
    "backup_data_fetched": "✅ Gold data fetched from backup API",
    "model_trained": "✅ Linear regression model trained for scalping",
    "prediction_made": "✅ Scalping prediction generated with regression confirmation"
}

# Enhanced Trading recommendation levels for Scalping
RECOMMENDATION_LEVELS = {
    "ULTRA_SCALP_BUY": {
        "min_confidence": 85,
        "min_signal_score": 9,
        "color": "#FF0000",
        "emoji": "⚡"
    },
    "SCALP_BUY": {
        "min_confidence": 75,
        "min_signal_score": 8,
        "color": "#FF6B6B",
        "emoji": "🎯"
    },
    "QUICK_BUY": {
        "min_confidence": 70,
        "min_signal_score": 7,
        "color": "#FFA500",
        "emoji": "🚀"
    },
    "ULTRA_SCALP_SELL": {
        "min_confidence": 85,
        "min_signal_score": 9,
        "color": "#FF0000",
        "emoji": "⚡"
    },
    "SCALP_SELL": {
        "min_confidence": 75,
        "min_signal_score": 8,
        "color": "#FF6B6B",
        "emoji": "🎯"
    },
    "QUICK_SELL": {
        "min_confidence": 70,
        "min_signal_score": 7,
        "color": "#FFA500",
        "emoji": "🚀"
    },
    "HOLD_SCALP": {
        "max_confidence": 70,
        "color": "#FFFF00",
        "emoji": "⏸️"
    }
}

# Ad settings
AD_SETTINGS = {
    "ad_duration_seconds": 10,
    "ad_client_id": "ca-pub-9612311218546127",
    "ad_slot_main": "1234567890",
    "ad_slot_footer": "0987654321",
    "ad_refresh_minutes": 30,
    "ad_required_for_analysis": True
}

# MetaTrader Integration Settings
MT5_SETTINGS = {
    "enabled": True,
    "server": "",
    "login": 0,
    "password": "",
    "timeout": 10000,
    "portable": False,
    "auto_trading_enabled": False,
    "max_slippage": 20,
    "magic_number": 234000
}

# Enhanced Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "gold_scalping_ai.log",
    "max_size_mb": 50,
    "backup_count": 10,
    "regression_analysis_logging": True,
    "quick_trade_logging": True
}

# Enhanced Backup and recovery settings
BACKUP_SETTINGS = {
    "auto_backup": True,
    "backup_interval_hours": 24,
    "max_backup_files": 10,
    "backup_path": "backups/",
    "model_backup": True
}

# Enhanced Real-time update settings
REALTIME_SETTINGS = {
    "update_interval_minutes": 5,
    "market_hours_only": True,
    "auto_refresh": False,
    "volatility_check_interval": 15,
    "quick_trade_update_interval": 1
}

# Machine Learning Model Settings for Linear Regression
ML_MODEL_SETTINGS = {
    "feature_importance_threshold": 0.01,
    "retrain_interval_hours": 24,
    "cross_validation_folds": 5,
    "quick_trade_features": ['price_change', 'price_range', 'sma_5', 'rsi_14']
}