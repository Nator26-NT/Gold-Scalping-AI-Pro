# web_model.py - Scalping Gold Predictor
import requests
import pandas as pd
import time
import numpy as np
from config import API_KEY, BASE_URL, TIMEFRAME_INTERVALS, RATE_LIMIT_DELAY
from ai_predictor import ScalpingGoldPredictor

class ForexDataFetcher:
    def __init__(self):
        self.api_key = API_KEY
        self.base_url = BASE_URL
    
    def fetch_forex_data(self, symbol: str, timeframe: str = "5min"):
        """Fetch gold data from Twelve Data API with specified timeframe"""
        if timeframe not in TIMEFRAME_INTERVALS:
            raise ValueError(f"Unsupported timeframe: {timeframe}")
        
        # Format symbol for API (e.g., XAU/USD)
        symbol_td = f"{symbol[:3]}/{symbol[3:]}"
        interval = TIMEFRAME_INTERVALS[timeframe]
        
        # Adjust outputsize based on timeframe for optimal performance
        outputsize = self._get_optimal_outputsize(timeframe)
        
        url = f"{self.base_url}?symbol={symbol_td}&interval={interval}&outputsize={outputsize}&apikey={self.api_key}"

        try:
            response = requests.get(url)
            data = response.json()
            
            if "values" not in data:
                if "message" in data:
                    raise ValueError(f"API Error: {data['message']}")
                raise ValueError(f"Error fetching data: {data}")

            df = pd.DataFrame(data["values"])
            df = self._process_dataframe(df)
            
            time.sleep(RATE_LIMIT_DELAY)  # Rate limiting
            return df
            
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Network error: {str(e)}")
    
    def _get_optimal_outputsize(self, timeframe: str) -> int:
        """Get optimal data points based on timeframe for performance"""
        outputsize_map = {
            "1min": 1440,
            "5min": 576,
            "15min": 384,
            "1h": 168,
            "4h": 126,
            "1day": 500,
            "1week": 260,
            "1month": 120
        }
        return outputsize_map.get(timeframe, 100)
    
    def _process_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Process and clean the dataframe for gold data"""
        df = df.rename(columns={
            "datetime": "date",
            "open": "open",
            "high": "high",
            "low": "low",
            "close": "close",
            "volume": "volume"
        })

        # Convert to numeric types
        numeric_columns = ["open", "high", "low", "close"]
        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        # Handle volume
        if "volume" in df.columns:
            df["volume"] = pd.to_numeric(df["volume"], errors="coerce").fillna(0)
        else:
            df["volume"] = 0

        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date").reset_index(drop=True)
        
        # Drop any rows with NaN values in critical columns
        df = df.dropna(subset=numeric_columns)
        
        return df

class WebGoldPredictor:
    def __init__(self):
        self.data_fetcher = ForexDataFetcher()
        self.predictor = ScalpingGoldPredictor()

    def perform_web_analysis(self, pair: str, timeframe: str):
        """Enhanced analysis using linear regression for gold scalping"""
        try:
            # Fetch data using your existing fetcher
            df = self.data_fetcher.fetch_forex_data(pair, timeframe)
            
            if len(df) < 30:  # Minimum for scalping analysis
                return {'error': 'Not enough historical data for gold scalping (minimum 30 data points required)'}
            
            # Train model using scalping predictor
            self.predictor.train_scalping_model(df)
            
            # Make prediction with scalping features
            result = self.predictor.predict_scalping_signal(df, timeframe)
            
            # Get additional price info
            current_price = df.iloc[-1]['close']
            previous_price = df.iloc[-2]['close']
            price_change = current_price - previous_price
            change_percent = (price_change / previous_price) * 100
            
            # Scalping recommendation based on multiple factors
            prediction = result['prediction']
            confidence = result['confidence']
            signal_score = result['signal_score']
            max_score = result['max_score']
            scalping_signals = result['scalping_signals']
            
            # Generate comprehensive recommendation for gold scalping
            if scalping_signals['signal_type'] == "ULTRA SCALP":
                recommendation = f"ULTRA SCALP {scalping_signals['direction']}"
                risk_level = "ULTRA HIGH"
                color = "#FF0000"
            elif scalping_signals['signal_type'] == "SCALP":
                recommendation = f"SCALP {scalping_signals['direction']}"
                risk_level = "HIGH"
                color = "#FF6B6B"
            elif scalping_signals['signal_type'] == "QUICK":
                recommendation = f"QUICK {scalping_signals['direction']}"
                risk_level = "MEDIUM"
                color = "#FFA500"
            else:
                recommendation = "HOLD - NO SCALPING"
                risk_level = "LOW"
                color = "#FFFF00"
            
            # Gold-specific timeframe advice for scalping
            timeframe_advice = self._get_gold_scalping_timeframe_advice(timeframe, result)
            
            return {
                'success': True,
                'symbol': pair,
                'timeframe': timeframe,
                'recommendation': recommendation,
                'confidence': round(confidence * 100, 1),
                'risk_level': risk_level,
                'color': color,
                'current_price': round(current_price, 2),
                'price_change': round(price_change, 2),
                'change_percent': round(change_percent, 2),
                'data_points': len(df),
                'latest_date': df.iloc[-1]['date'].strftime('%Y-%m-%d %H:%M'),
                'timeframe_advice': timeframe_advice,
                'probabilities': {
                    'buy_probability': round(result['probabilities'][1] * 100, 1),
                    'sell_probability': round(result['probabilities'][0] * 100, 1)
                },
                # Enhanced features
                'signal_score': signal_score,
                'max_score': max_score,
                'support_level': round(result['support_level'], 2),
                'resistance_level': round(result['resistance_level'], 2),
                'regression_slope': round(result['regression_slope'], 6),
                'scalping_signals': scalping_signals,
                'market_session': self._get_market_session()
            }
            
        except Exception as e:
            return {'error': f'Gold scalping analysis failed: {str(e)}'}
    
    def _get_gold_scalping_timeframe_advice(self, timeframe: str, result: dict) -> str:
        """Get gold-specific timeframe advice for scalping"""
        base_advice = {
            "1min": "ULTRA-FAST SCALPING: Execute immediately, hold 30sec-2min, target 3-5 pips",
            "5min": "RAPID SCALPING: Quick execution, hold 2-5min, target 4-6 pips",
            "15min": "MOMENTUM SCALPING: Slightly longer holds, 5-15min, target 5-8 pips",
            "30min": "SWING SCALPING: Longer positions, 15-30min, target 6-10 pips",
            "1h": "INTRADAY SWING: Not ideal for scalping, consider longer timeframes",
            "4h": "SWING TRADING: Not recommended for scalping",
            "1day": "POSITION TRADING: Avoid scalping on daily timeframe",
            "1week": "INVESTMENT HORIZON: Not suitable for scalping",
            "1month": "LONG-TERM: Completely unsuitable for scalping"
        }.get(timeframe, "Consider gold's role as inflation hedge and safe-haven asset in your strategy.")
        
        # Add regression trend info
        slope = result.get('regression_slope', 0)
        if abs(slope) > 0.002:
            trend_info = " ⚡ EXTREME TREND - Perfect for scalping!"
        elif abs(slope) > 0.001:
            trend_info = " 📈 Strong trend - Good for scalping."
        else:
            trend_info = " ➡️ Sideways - Range scalping only."
            
        return base_advice + trend_info
    
    def _get_market_session(self):
        """Get current market session for gold trading"""
        from datetime import datetime
        hour = datetime.utcnow().hour
        
        if 7 <= hour < 16: 
            return "london"
        elif 13 <= hour < 22: 
            return "new_york"
        elif 0 <= hour < 9: 
            return "asia"
        else: 
            return "other"