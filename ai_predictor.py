# ai_predictor.py - Scalping Gold Predictor
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from config import LINEAR_MODEL_SETTINGS, REGRESSION_SETTINGS

class ScalpingGoldPredictor:
    def __init__(self, lookback_period=30, regression_window=10):
        self.model = None
        self.feature_columns = []
        self.is_trained = False
        self.lookback_period = lookback_period
        self.regression_window = regression_window
        self.target_std = 0.01
        self.training_stats = {}
        
    def calculate_confidence_tier(self, confidence):
        """Calculate confidence tier for scalping predictions"""
        if confidence >= 0.85:
            return "ultra_scalp", 1, 75
        elif confidence >= 0.75:
            return "scalp", 2, 50
        elif confidence >= 0.70:
            return "quick", 3, 30
        else:
            return "hold", 0, 0
    
    def calculate_scalping_regression_trend(self, prices):
        """Calculate fast regression analysis for scalping"""
        if len(prices) < self.regression_window:
            return {'slope': 0, 'r_squared': 0, 'trend_strength': 'weak', 'direction': 'neutral'}
            
        try:
            x = np.arange(len(prices)).reshape(-1, 1)
            y = prices.values
            
            model = LinearRegression()
            model.fit(x, y)
            
            slope = model.coef_[0]
            y_pred = model.predict(x)
            
            # Calculate R-squared
            ss_res = np.sum((y - y_pred) ** 2)
            ss_tot = np.sum((y - np.mean(y)) ** 2)
            r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
            
            # Normalize slope by average price for sensitivity
            normalized_slope = slope / np.mean(y) if np.mean(y) != 0 else slope
            
            # More sensitive trend strength for scalping
            if abs(normalized_slope) > REGRESSION_SETTINGS["trend_strength_strong"]:
                trend_strength = "very_strong"
            elif abs(normalized_slope) > REGRESSION_SETTINGS["trend_strength_weak"] * 2:
                trend_strength = "strong"
            elif abs(normalized_slope) > REGRESSION_SETTINGS["trend_strength_weak"]:
                trend_strength = "moderate"
            else:
                trend_strength = "weak"
                
            # Determine direction
            if normalized_slope > REGRESSION_SETTINGS["slope_significance"]:
                direction = "bullish"
            elif normalized_slope < -REGRESSION_SETTINGS["slope_significance"]:
                direction = "bearish"
            else:
                direction = "neutral"
            
            return {
                'slope': slope,
                'normalized_slope': normalized_slope,
                'r_squared': r_squared,
                'trend_strength': trend_strength,
                'direction': direction,
                'intercept': model.intercept_
            }
        except Exception as e:
            return {'slope': 0, 'r_squared': 0, 'trend_strength': 'weak', 'direction': 'neutral'}
    
    def calculate_scalping_support_resistance(self, df, window=15):
        """Calculate dynamic support and resistance levels for scalping"""
        if len(df) < window:
            return {'support': 0, 'resistance': 0, 'pivot': 0, 'strength': 'weak'}
            
        try:
            # Use shorter windows for scalping
            recent_high = df['high'].rolling(window=window).max().iloc[-1]
            recent_low = df['low'].rolling(window=window).min().iloc[-1]
            
            # Fibonacci levels for scalping
            price_range = recent_high - recent_low
            fib_levels = {
                '0.236': recent_high - 0.236 * price_range,
                '0.382': recent_high - 0.382 * price_range,
                '0.500': recent_high - 0.500 * price_range,
                '0.618': recent_high - 0.618 * price_range
            }
            
            # Pivot points for intraday
            pivot = (df['high'].iloc[-1] + df['low'].iloc[-1] + df['close'].iloc[-1]) / 3
            r1 = 2 * pivot - df['low'].iloc[-1]
            s1 = 2 * pivot - df['high'].iloc[-1]
            
            # Determine key levels for scalping
            resistance = max(recent_high, r1, fib_levels['0.382'])
            support = min(recent_low, s1, fib_levels['0.618'])
            
            return {
                'support': support,
                'resistance': resistance,
                'pivot': pivot,
                'strength': "scalping",
                'fib_levels': fib_levels
            }
        except Exception as e:
            return {'support': 0, 'resistance': 0, 'pivot': 0, 'strength': 'weak'}
    
    def calculate_scalping_indicators(self, df):
        """Calculate fast technical indicators for scalping"""
        indicators = {}
        
        try:
            # Fast RSI for scalping
            indicators['rsi_7'] = self._calculate_rsi(df['close'], 7)
            indicators['rsi_14'] = self._calculate_rsi(df['close'], 14)
            
            # Fast Moving Averages for scalping
            for period in [3, 5, 8, 13]:
                indicators[f'sma_{period}'] = df['close'].rolling(period).mean()
                indicators[f'ema_{period}'] = df['close'].ewm(span=period).mean()
            
            # Fast volatility for scalping
            indicators['volatility_3'] = df['close'].pct_change().rolling(3).std()
            indicators['volatility_5'] = df['close'].pct_change().rolling(5).std()
            
            # Momentum for scalping
            indicators['momentum_3'] = df['close'].pct_change(3)
            indicators['momentum_5'] = df['close'].pct_change(5)
            
            # Price acceleration
            indicators['acceleration'] = df['close'].pct_change(3) - df['close'].pct_change(5)
            
            return indicators
            
        except Exception as e:
            return {}
    
    def _calculate_rsi(self, prices, period=14):
        """Calculate RSI indicator"""
        try:
            delta = prices.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
            rs = gain / loss
            rsi = 100 - (100 / (1 + rs))
            return rsi.fillna(50)
        except:
            return pd.Series([50] * len(prices), index=prices.index)
    
    def create_scalping_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Create fast features for scalping"""
        df = data.copy()
        
        try:
            # Fast price features
            df['price_range_pct'] = (df['high'] - df['low']) / df['open']
            df['price_change_pct'] = (df['close'] - df['open']) / df['open']
            df['body_size_ratio'] = abs(df['close'] - df['open']) / (df['high'] - df['low']).replace(0, 0.0001)
            
            # Fast volatility features
            df['volatility_3'] = df['close'].pct_change().rolling(3).std()
            df['volatility_5'] = df['close'].pct_change().rolling(5).std()
            
            # Fast momentum features
            df['momentum_3'] = df['close'].pct_change(3)
            df['momentum_5'] = df['close'].pct_change(5)
            
            # Fast regression features
            regression_features = []
            for i in range(len(df)):
                if i >= self.regression_window:
                    window_data = df['close'].iloc[i-self.regression_window:i]
                    trend_data = self.calculate_scalping_regression_trend(window_data)
                    regression_features.append({
                        'regression_slope': trend_data['slope'],
                        'regression_r_squared': trend_data['r_squared'],
                        'trend_strength': 2 if trend_data['trend_strength'] == 'very_strong' else 1 if trend_data['trend_strength'] == 'strong' else 0,
                        'trend_direction': 1 if trend_data['direction'] == 'bullish' else -1 if trend_data['direction'] == 'bearish' else 0
                    })
                else:
                    regression_features.append({
                        'regression_slope': 0,
                        'regression_r_squared': 0,
                        'trend_strength': 0,
                        'trend_direction': 0
                    })
            
            regression_df = pd.DataFrame(regression_features, index=df.index)
            df = pd.concat([df, regression_df], axis=1)
            
            # Add fast technical indicators
            technical_indicators = self.calculate_scalping_indicators(df)
            for name, indicator in technical_indicators.items():
                if isinstance(indicator, pd.Series):
                    df[name] = indicator
            
            return df.fillna(0)
            
        except Exception as e:
            # Fallback to basic features
            df = data.copy()
            df['price_range_pct'] = (df['high'] - df['low']) / df['open']
            df['price_change_pct'] = (df['close'] - df['open']) / df['open']
            return df.fillna(0)
    
    def prepare_scalping_target(self, data: pd.DataFrame, prediction_horizon: int = 1) -> pd.Series:
        """Prepare target for scalping (next candle direction)"""
        try:
            # For scalping, predict next candle direction
            future_price = data['close'].shift(-prediction_horizon)
            current_price = data['close']
            future_return = (future_price - current_price) / current_price
            
            # Convert to binary: 1 if return > 0.05% (scalping threshold), else 0
            target = (future_return > 0.0005).astype(int)
            return target.fillna(0)
        except:
            return pd.Series([0] * len(data), index=data.index)
    
    def train_scalping_model(self, data: pd.DataFrame):
        """Train linear regression model for scalping"""
        try:
            # Create fast features for scalping
            df_with_features = self.create_scalping_features(data)
            
            # Prepare scalping target
            target = self.prepare_scalping_target(df_with_features, LINEAR_MODEL_SETTINGS["prediction_horizon"])
            
            # Select optimal features for scalping
            self.feature_columns = [
                'price_change_pct', 'price_range_pct', 'body_size_ratio',
                'volatility_3', 'volatility_5',
                'momentum_3', 'momentum_5',
                'regression_slope', 'regression_r_squared', 'trend_direction',
                'rsi_7', 'rsi_14'
            ]
            
            available_features = [col for col in self.feature_columns if col in df_with_features.columns]
            X = df_with_features[available_features]
            y = target
            
            # Remove NaN values
            valid_indices = ~(X.isna().any(axis=1) | y.isna())
            X_clean = X[valid_indices]
            y_clean = y[valid_indices]
            
            if len(X_clean) < LINEAR_MODEL_SETTINGS["min_data_points"]:
                raise ValueError("Insufficient data for scalping training")
            
            # Store training statistics
            self.training_stats = {
                'target_std': y_clean.std(),
                'target_mean': y_clean.mean(),
                'feature_means': X_clean.mean(),
                'feature_stds': X_clean.std()
            }
            
            if self.training_stats['target_std'] == 0:
                self.training_stats['target_std'] = 0.01
            
            # Train linear regression model
            self.model = LinearRegression()
            self.model.fit(X_clean, y_clean)
            
            # Calculate training performance
            y_pred = self.model.predict(X_clean)
            training_r2 = 1 - (np.sum((y_clean - y_pred) ** 2) / np.sum((y_clean - y_clean.mean()) ** 2))
            self.training_stats['training_r2'] = training_r2
            
            self.is_trained = True
            
            return self.model
            
        except Exception as e:
            raise ValueError(f"Scalping model training failed: {str(e)}")
    
    def calculate_scalping_confidence(self, prediction, current_features):
        """Calculate confidence score for scalping predictions"""
        try:
            if not self.is_trained:
                return 0.5
            
            # Higher sensitivity for scalping
            normalized_pred = abs(prediction) / (self.training_stats['target_std'] * 2)
            
            # Feature distance scoring
            feature_distances = []
            for i, feature in enumerate(current_features):
                if i < len(self.training_stats['feature_means']):
                    mean = self.training_stats['feature_means'].iloc[i]
                    std = self.training_stats['feature_stds'].iloc[i]
                    if std > 0:
                        z_score = abs(feature - mean) / std
                        feature_distances.append(min(z_score, 2))  # Tighter cap for scalping
            
            avg_feature_distance = np.mean(feature_distances) if feature_distances else 1.0
            
            # More aggressive confidence calculation for scalping
            prediction_confidence = 1 / (1 + np.exp(-3 * normalized_pred))
            feature_confidence = 1 / (1 + np.exp(avg_feature_distance - 0.5))  # Less penalty
            
            # Use training R² as base confidence multiplier
            r2_multiplier = max(0.4, self.training_stats.get('training_r2', 0.6))
            
            final_confidence = prediction_confidence * feature_confidence * r2_multiplier
            
            return min(max(final_confidence, 0.1), 0.95)
            
        except:
            return 0.5
    
    def calculate_scalping_signal_score(self, df, current_price, prediction, confidence, timeframe):
        """Calculate comprehensive signal score for scalping"""
        try:
            score = 5.0  # Base score
            
            # 1. Regression Trend Strength (30%)
            trend_data = self.calculate_scalping_regression_trend(df['close'].iloc[-self.regression_window:])
            if trend_data['trend_strength'] == 'very_strong':
                trend_score = 3.0
            elif trend_data['trend_strength'] == 'strong':
                trend_score = 2.0
            elif trend_data['trend_strength'] == 'moderate':
                trend_score = 1.0
            else:
                trend_score = 0.0
            
            # Trend alignment bonus
            if (prediction == 1 and trend_data['direction'] == 'bullish') or (prediction == 0 and trend_data['direction'] == 'bearish'):
                trend_score *= 1.3
            
            score += trend_score
            
            # 2. Support/Resistance Alignment (25%)
            levels = self.calculate_scalping_support_resistance(df)
            if levels['support'] > 0 and levels['resistance'] > 0:
                price_range = levels['resistance'] - levels['support']
                if price_range > 0:
                    if prediction == 1:  # BUY signal
                        distance_to_support = abs(current_price - levels['support'])
                        support_proximity = 1 - (distance_to_support / price_range)
                        sr_score = support_proximity * 2.5
                    else:  # SELL signal
                        distance_to_resistance = abs(current_price - levels['resistance'])
                        resistance_proximity = 1 - (distance_to_resistance / price_range)
                        sr_score = resistance_proximity * 2.5
                    
                    score += sr_score
            
            # 3. Timeframe-based Score (20%)
            if timeframe in ["1min", "5min"]:
                timeframe_score = 2.0  # Best for scalping
            elif timeframe == "15min":
                timeframe_score = 1.5
            else:
                timeframe_score = 1.0
            
            score += timeframe_score
            
            # 4. Confidence-based Score (15%)
            confidence_score = confidence * 1.5
            score += confidence_score
            
            # 5. Volatility Score (10%) - Gold needs some volatility for scalping
            volatility = df['close'].pct_change().std()
            if 0.001 < volatility < 0.005:  # Ideal volatility range for gold scalping
                volatility_score = 1.0
            else:
                volatility_score = 0.5
            
            score += volatility_score
            
            return min(max(score, 0), 10), 10
            
        except:
            return 5.0, 10
    
    def generate_scalping_signals(self, prediction, confidence, signal_score, timeframe):
        """Generate scalping-specific trading signals"""
        signals = []
        
        # Base signal strength
        if confidence >= 0.85 and signal_score >= 9:
            signal_type = "ULTRA SCALP"
            signal_class = "ultra-scalping"
        elif confidence >= 0.75 and signal_score >= 8:
            signal_type = "SCALP"
            signal_class = "scalping-signal"
        elif confidence >= 0.70 and signal_score >= 7:
            signal_type = "QUICK"
            signal_class = "quick-trade-signal"
        else:
            signal_type = "HOLD"
            signal_class = "neutral-signal"
        
        # Direction
        direction = "BUY" if prediction == 1 else "SELL"
        
        # Timeframe-specific signals
        if timeframe == "1min":
            signals.append(f"⚡ ULTRA-FAST {direction} - 1min Scalping")
            signals.append("🎯 Target: 3-5 pips | Hold: 30sec-2min")
        elif timeframe == "5min":
            signals.append(f"🚀 RAPID {direction} - 5min Scalping")
            signals.append("🎯 Target: 4-6 pips | Hold: 2-5min")
        elif timeframe == "15min":
            signals.append(f"📈 MOMENTUM {direction} - 15min Scalping")
            signals.append("🎯 Target: 5-8 pips | Hold: 5-15min")
        
        # Confidence signals
        if confidence >= 0.85:
            signals.append("💎 EXTREME CONFIDENCE - Aggressive Entry")
        elif confidence >= 0.75:
            signals.append("🔥 HIGH CONFIDENCE - Strong Signal")
        elif confidence >= 0.70:
            signals.append("⚠️ MODERATE CONFIDENCE - Caution Advised")
        
        # Risk management signals
        signals.append("⏱️ SCALPING MODE ACTIVE")
        signals.append("🔒 Tight Stops | Quick Profits")
        
        return {
            'signal_type': signal_type,
            'direction': direction,
            'signals': signals,
            'signal_class': signal_class,
            'risk_level': 'HIGH' if signal_type == "ULTRA SCALP" else 'MEDIUM' if signal_type == "SCALP" else 'LOW'
        }
    
    def predict_scalping_signal(self, latest_data: pd.DataFrame, timeframe: str):
        """Make comprehensive scalping prediction"""
        if not self.is_trained:
            return self._default_scalping_prediction(latest_data, timeframe)
        
        try:
            # Create features for scalping prediction
            latest_with_features = self.create_scalping_features(latest_data)
            available_features = [col for col in self.feature_columns if col in latest_with_features.columns]
            
            if not available_features:
                return self._default_scalping_prediction(latest_data, timeframe)
            
            X_new = latest_with_features[available_features].iloc[-1:].fillna(0)
            
            # Get linear regression prediction
            prediction_continuous = self.model.predict(X_new)[0]
            
            # Convert to binary prediction
            prediction_binary = 1 if prediction_continuous > 0 else 0
            
            # Calculate scalping confidence
            confidence = self.calculate_scalping_confidence(prediction_continuous, X_new.iloc[0].values)
            
            # Get additional market information
            current_price = latest_data['close'].iloc[-1]
            support_resistance = self.calculate_scalping_support_resistance(latest_data)
            regression_trend = self.calculate_scalping_regression_trend(latest_data['close'].iloc[-self.regression_window:])
            
            # Calculate scalping-specific signal score
            signal_score, max_score = self.calculate_scalping_signal_score(
                latest_data, current_price, prediction_binary, confidence, timeframe
            )
            
            # Generate scalping signals
            scalping_signals = self.generate_scalping_signals(prediction_binary, confidence, signal_score, timeframe)
            
            return {
                'prediction': prediction_binary,
                'prediction_continuous': prediction_continuous,
                'confidence': confidence,
                'probabilities': [1-confidence, confidence] if prediction_binary == 1 else [confidence, 1-confidence],
                'signal_score': signal_score,
                'max_score': max_score,
                'support_level': support_resistance['support'],
                'resistance_level': support_resistance['resistance'],
                'regression_slope': regression_trend['slope'],
                'regression_r_squared': regression_trend['r_squared'],
                'trend_direction': regression_trend['direction'],
                'trend_strength': regression_trend['trend_strength'],
                'current_price': current_price,
                'scalping_signals': scalping_signals,
                'timeframe': timeframe,
                'model_type': 'Scalping Linear Regression'
            }
            
        except Exception as e:
            return self._default_scalping_prediction(latest_data, timeframe)
    
    def _default_scalping_prediction(self, latest_data, timeframe):
        """Return default scalping prediction when model fails"""
        current_price = latest_data['close'].iloc[-1] if len(latest_data) > 0 else 0
        
        return {
            'prediction': 0,
            'prediction_continuous': 0,
            'confidence': 0.5,
            'probabilities': [0.5, 0.5],
            'signal_score': 5,
            'max_score': 10,
            'support_level': 0,
            'resistance_level': 0,
            'regression_slope': 0,
            'regression_r_squared': 0,
            'trend_direction': 'neutral',
            'trend_strength': 'weak',
            'current_price': current_price,
            'scalping_signals': {
                'signal_type': 'HOLD',
                'direction': 'HOLD',
                'signals': ['System calibrating - No scalping signal'],
                'signal_class': 'neutral-signal',
                'risk_level': 'LOW'
            },
            'timeframe': timeframe,
            'model_type': 'Scalping Fallback'
        }

# Legacy compatibility
class LinearGoldPredictor(ScalpingGoldPredictor):
    """Legacy class for backward compatibility"""
    pass

class AdvancedForexPredictor:
    """Legacy class - use ScalpingGoldPredictor for new implementations"""
    def __init__(self, *args, **kwargs):
        self.linear_predictor = ScalpingGoldPredictor(*args, **kwargs)
    
    def train_model(self, data, timeframe=None):
        return self.linear_predictor.train_scalping_model(data)
    
    def predict_with_confidence(self, data):
        return self.linear_predictor.predict_scalping_signal(data, "5min")