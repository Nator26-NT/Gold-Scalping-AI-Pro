# risk_manager.py - Scalping Risk Management
import numpy as np
from datetime import datetime
from config import PIP_TARGETS, SESSION_MULTIPLIERS, PAIR_VOLATILITY, EVENT_MULTIPLIERS, QUICK_TRADE_PIP_TARGETS

class AdvancedRiskManager:
    @staticmethod
    def calculate_volatility_adjustment(data: dict, symbol: str, timeframe: str) -> float:
        """Fixed volatility adjustment - always returns 1.0"""
        return 1.0
    
    @staticmethod
    def calculate_atr_multiplier(data: dict, timeframe: str) -> float:
        """Fixed ATR multiplier - always returns 1.0"""
        return 1.0
    
    @staticmethod
    def calculate_pattern_multiplier(data: dict) -> float:
        """Fixed pattern multiplier - always returns 1.0"""
        return 1.0
    
    @staticmethod
    def calculate_market_condition_multiplier(data: dict) -> float:
        """Fixed market condition multiplier - always returns 1.0"""
        return 1.0
    
    @staticmethod
    def get_tactical_pip_targets(timeframe: str, symbol: str, data: dict = None) -> dict:
        """Get scalping pip targets for all pairs and timeframes"""
        if timeframe not in PIP_TARGETS:
            timeframe = "5min"
        
        base_config = PIP_TARGETS[timeframe]
        
        return {
            "sl_pips": base_config["sl_pips"],
            "tp_pips": base_config["tp_pips"],
            "pip_target": base_config["tp_pips"],
            "hold_period": base_config["hold_period"],
            "description": base_config["description"],
            "risk_reward": base_config["risk_reward"],
            "volatility_adjustment": 1.0,
            "pattern_adjustment": 1.0,
            "combined_adjustment": 1.0,
            "base_sl": base_config["sl_pips"],
            "base_tp": base_config["tp_pips"]
        }
    
    @staticmethod
    def calculate_tactical_tp_sl_levels(current_price: float, direction: int, timeframe: str, symbol: str, data: dict = None) -> dict:
        """Calculate TP/SL levels with scalping targets"""
        pip_config = AdvancedRiskManager.get_tactical_pip_targets(timeframe, symbol, data)
        
        stop_loss_pips = pip_config["sl_pips"]
        take_profit_pips = pip_config["tp_pips"]
        pip_value = 0.0001
        
        if direction == 1:  # BUY
            take_profit_price = current_price + (take_profit_pips * pip_value)
            stop_loss_price = current_price - (stop_loss_pips * pip_value)
        else:  # SELL
            take_profit_price = current_price - (take_profit_pips * pip_value)
            stop_loss_price = current_price + (stop_loss_pips * pip_value)
        
        actual_ratio = take_profit_pips / stop_loss_pips if stop_loss_pips > 0 else 1.0
        
        return {
            'take_profit': round(take_profit_price, 5),
            'stop_loss': round(stop_loss_price, 5),
            'tp_pips': take_profit_pips,
            'sl_pips': stop_loss_pips,
            'reward_risk_ratio': round(actual_ratio, 2),
            'hold_period': pip_config["hold_period"],
            'pip_target': take_profit_pips,
            'description': pip_config["description"],
            'volatility_adjustment': pip_config["volatility_adjustment"],
            'pattern_adjustment': pip_config["pattern_adjustment"],
            'combined_adjustment': pip_config["combined_adjustment"],
            'risk_reward': pip_config["risk_reward"],
            'base_sl': pip_config["base_sl"],
            'base_tp': pip_config["base_tp"]
        }
    
    @staticmethod
    def calculate_tactical_position_size(account_balance: float, risk_per_trade: float, stop_loss_pips: float, confidence: str) -> tuple:
        """Calculate position size with confidence-based adjustments for scalping"""
        base_risk_amount = account_balance * (risk_per_trade / 100)
        
        # Confidence-based risk adjustment for scalping
        confidence_multiplier = {
            "ultra_scalp": 1.2,    # 20% more on ultra scalp
            "scalp": 1.0,          # Standard risk
            "quick": 0.8,          # 20% less on quick
            "hold": 0.3,           # 70% less on hold
        }.get(confidence, 1.0)
        
        adjusted_risk = base_risk_amount * confidence_multiplier
        pip_value = 10  # Standard lot pip value
        
        # Calculate position size (in units)
        if stop_loss_pips > 0:
            position_size = adjusted_risk / (stop_loss_pips * pip_value * 0.0001)
        else:
            position_size = adjusted_risk / (5 * pip_value * 0.0001)  # Default 5 pip stop for scalping
        
        # Convert to standard units (1000 units = 0.01 lot)
        position_units = int(position_size * 1000)
        
        return position_units, confidence_multiplier

    @staticmethod
    def get_quick_trade_pip_targets(timeframe: str, symbol: str, data: dict = None) -> dict:
        """Get scalping pip targets for quick trading"""
        if timeframe not in QUICK_TRADE_PIP_TARGETS:
            timeframe = "5min"
        
        base_config = QUICK_TRADE_PIP_TARGETS[timeframe]
        
        return {
            "sl_pips": base_config["sl_pips"],
            "tp_pips": base_config["tp_pips"],
            "pip_target": base_config["tp_pips"],
            "hold_period": base_config["hold_period"],
            "description": base_config["description"],
            "risk_reward": base_config["risk_reward"],
            "volatility_adjustment": 1.0,
            "pattern_adjustment": 1.0,
            "combined_adjustment": 1.0
        }

    @staticmethod
    def calculate_quick_trade_volatility(data: dict, timeframe: str) -> float:
        """Fixed volatility for quick trades - always returns 1.0"""
        return 1.0

class RiskManager:
    @staticmethod
    def get_pip_targets(timeframe: str) -> dict:
        """Get scalping pip targets based on timeframe"""
        if timeframe not in PIP_TARGETS:
            timeframe = "5min"
        
        config = PIP_TARGETS[timeframe]
        
        return {
            "sl_pips": config["sl_pips"],
            "tp_pips": config["tp_pips"],
            "pip_target": config["tp_pips"],
            "hold_period": config["hold_period"],
            "description": config["description"]
        }
    
    @staticmethod
    def calculate_tp_sl_levels(current_price: float, direction: int, timeframe: str) -> dict:
        """Calculate TP/SL levels with scalping values"""
        pip_config = RiskManager.get_pip_targets(timeframe)
        
        stop_loss_pips = pip_config["sl_pips"]
        take_profit_pips = pip_config["tp_pips"]
        pip_value = 0.0001
        
        if direction == 1:  # BUY
            take_profit_price = current_price + (take_profit_pips * pip_value)
            stop_loss_price = current_price - (stop_loss_pips * pip_value)
        else:  # SELL
            take_profit_price = current_price - (take_profit_pips * pip_value)
            stop_loss_price = current_price + (stop_loss_pips * pip_value)
        
        actual_ratio = take_profit_pips / stop_loss_pips if stop_loss_pips > 0 else 1.0
        
        return {
            'take_profit': round(take_profit_price, 5),
            'stop_loss': round(stop_loss_price, 5),
            'tp_pips': take_profit_pips,
            'sl_pips': stop_loss_pips,
            'reward_risk_ratio': round(actual_ratio, 2),
            'hold_period': pip_config["hold_period"],
            'pip_target': take_profit_pips,
            'description': pip_config["description"]
        }
    
    @staticmethod
    def calculate_position_size(account_balance: float, risk_per_trade: float, stop_loss_pips: int) -> int:
        """Calculate position size for scalping"""
        risk_amount = account_balance * (risk_per_trade / 100)
        pip_value = 10
        position_size = risk_amount / (stop_loss_pips * pip_value)
        return int(position_size * 1000)

def get_market_session():
    """Get current market session based on UTC time with enhanced logic"""
    hour = datetime.utcnow().hour
    minute = datetime.utcnow().minute
    
    # Enhanced session detection
    if 7 <= hour < 16: 
        return "london"
    elif 13 <= hour < 22: 
        return "new_york" 
    elif 0 <= hour < 9: 
        return "asia"
    elif (hour == 12 and minute >= 30) or (hour == 13 and minute <= 30):
        return "overlap"  # London/NY overlap
    else: 
        return "other"

def generate_trading_signals(prediction: int, patterns: dict, confidence: float) -> dict:
    """Generate enhanced trading signals for scalping"""
    signals = []
    
    # Base scalping signals
    if prediction == 1 and confidence > 0.7:
        if confidence > 0.85:
            signals.append("⚡ ULTRA SCALP BUY SIGNAL")
        elif confidence > 0.75:
            signals.append("🎯 SCALP BUY SIGNAL")
        else:
            signals.append("🚀 QUICK BUY SIGNAL")
    elif prediction == 0 and confidence > 0.7:
        if confidence > 0.85:
            signals.append("⚡ ULTRA SCALP SELL SIGNAL")
        elif confidence > 0.75:
            signals.append("🎯 SCALP SELL SIGNAL")
        else:
            signals.append("🚀 QUICK SELL SIGNAL")
    
    # Confidence-based recommendations for scalping
    if confidence >= 0.85:
        recommendation = "ULTRA HIGH CONFIDENCE - AGGRESSIVE SCALPING"
        risk_level = "ULTRA HIGH"
    elif confidence >= 0.75:
        recommendation = "HIGH CONFIDENCE - AGGRESSIVE SCALPING"
        risk_level = "HIGH"
    elif confidence >= 0.70:
        recommendation = "MODERATE CONFIDENCE - CAUTIOUS SCALPING"
        risk_level = "MEDIUM"
    elif confidence >= 0.60:
        recommendation = "LOW CONFIDENCE - LIMITED SCALPING"
        risk_level = "LOW"
    else:
        recommendation = "VERY LOW CONFIDENCE - AVOID SCALPING"
        risk_level = "AVOID"
    
    # Scalping-specific signals
    signals.append("⏱️ SCALPING MODE ACTIVE")
    signals.append("🔒 TIGHT STOP LOSSES")
    signals.append("💎 QUICK PROFIT TAKING")
    
    # Pattern-based signals
    if patterns:
        if patterns.get('double_top'):
            signals.append("⚠️ DOUBLE TOP PATTERN - Bearish Bias")
        if patterns.get('double_bottom'):
            signals.append("⚠️ DOUBLE BOTTOM PATTERN - Bullish Bias")
    
    return {
        'active_signals': signals,
        'trading_recommendation': recommendation,
        'signal_strength': 'ULTRA STRONG' if confidence >= 0.85 else 'STRONG' if confidence >= 0.75 else 'MODERATE' if confidence >= 0.70 else 'WEAK',
        'risk_level': risk_level
    }