# app.py - Gold Scalping AI Pro
import streamlit as st
from datetime import datetime
import time
import numpy as np
from config import MOBILE_CSS, ALL_TIMEFRAMES, QUICK_PAIRS, GOLD_PAIRS, SCALPING_TIMEFRAMES
from web_model import WebGoldPredictor
from risk_manager import RiskManager, get_market_session, generate_trading_signals

def initialize_session_state():
    """Initialize session state variables for scalping"""
    if 'symbol' not in st.session_state:
        st.session_state.symbol = "XAUUSD"
    if 'timeframe' not in st.session_state:
        st.session_state.timeframe = "5min"
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'last_analysis' not in st.session_state:
        st.session_state.last_analysis = None

def perform_scalping_analysis(symbol: str, timeframe: str) -> dict:
    """Perform scalping analysis for gold pairs"""
    try:
        # Use the WebGoldPredictor
        predictor = WebGoldPredictor()
        
        with st.spinner("⚡ SCALPING AI analyzing gold market..."):
            result = predictor.perform_web_analysis(symbol, timeframe)
        
        if 'error' in result:
            return {'error': result['error']}
        
        if not result.get('success', False):
            return {'error': 'Scalping analysis failed - no results returned'}
        
        # Enhanced prediction handling for scalping
        prediction = 1 if "BUY" in result['recommendation'] else 0
        confidence = result['confidence']
        confidence_decimal = confidence / 100

        # Enhanced probability handling
        probabilities = result.get('probabilities', {})
        
        # Scalping confidence tier
        signal_score = result.get('signal_score', 0)
        max_score = result.get('max_score', 10)
        
        if signal_score is None or np.isnan(signal_score):
            signal_score = 5
        if max_score is None or np.isnan(max_score) or max_score == 0:
            max_score = 10
            
        score_ratio = signal_score / max_score
        
        # Scalping-specific confidence tiers
        confidence_tier = "quick"
        num_trades = 3
        if confidence >= 85 and score_ratio >= 0.9:
            confidence_tier = "ultra_scalp"
            num_trades = 1
        elif confidence >= 75 and score_ratio >= 0.8:
            confidence_tier = "scalp"
            num_trades = 2
        elif confidence >= 70 and score_ratio >= 0.7:
            confidence_tier = "quick"
            num_trades = 3
        else:
            confidence_tier = "hold"
            num_trades = 0
        
        # Calculate TP/SL levels for scalping
        current_price = result['current_price']
        tp_sl_levels = RiskManager.calculate_tp_sl_levels(current_price, prediction, timeframe)
        
        # Market context
        market_session = result.get('market_session', 'unknown')
        
        # Generate scalping trading signals
        signals = generate_scalping_signals(prediction, confidence_decimal, signal_score, timeframe)
        
        # Add scalping-specific signals based on regression analysis
        regression_slope = result.get('regression_slope', 0)
        if regression_slope is None or np.isnan(regression_slope):
            regression_slope = 0
            
        if regression_slope > 0.002:
            signals['active_signals'].append("⚡ STRONG UPTREND - Perfect for Scalping")
        elif regression_slope < -0.002:
            signals['active_signals'].append("⚡ STRONG DOWNTREND - Perfect for Scalping")
        
        # Build scalping final result
        final_result = {
            'success': True,
            'symbol': symbol,
            'timeframe': timeframe,
            'analysis_timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            
            # AI Prediction
            'prediction': 'BUY' if prediction == 1 else 'SELL',
            'confidence': confidence,
            'confidence_tier': confidence_tier,
            'probabilities': probabilities,
            
            # Scalping Trading Plan
            'trading_plan': {
                'recommended_trades': num_trades,
                'pip_target': tp_sl_levels['pip_target'],
                'sl_pips': tp_sl_levels['sl_pips'],
                'tp_pips': tp_sl_levels['tp_pips'],
                'take_profit': tp_sl_levels['take_profit'],
                'stop_loss': tp_sl_levels['stop_loss'],
                'reward_risk_ratio': tp_sl_levels['reward_risk_ratio'],
                'hold_period': tp_sl_levels['hold_period'],
                'description': tp_sl_levels['description']
            },
            
            # Market Context
            'market_session': market_session,
            'current_price': current_price,
            'price_change': f"{result['change_percent']}%",
            
            # Trading Signals
            'signals': signals,
            
            # Enhanced Technical Analysis for Scalping
            'signal_score': signal_score,
            'max_score': max_score,
            'support_level': result.get('support_level'),
            'resistance_level': result.get('resistance_level'),
            'regression_slope': regression_slope,
            'pattern_alignment': 'Scalping Model Active',
            
            # Additional info from web model
            'risk_level': result.get('risk_level', 'Medium Risk'),
            'data_points': result.get('data_points', 0),
            'timeframe_advice': result.get('timeframe_advice', ''),
            'latest_date': result.get('latest_date', ''),
            'color': result.get('color', '#FF6B6B'),
            'scalping_signals': result.get('scalping_signals', {})
        }
        
        return final_result
        
    except Exception as e:
        return {'error': f'Scalping analysis failed: {str(e)}'}

def generate_scalping_signals(prediction: int, confidence: float, signal_score: float, timeframe: str) -> dict:
    """Generate scalping-specific trading signals"""
    signals = []
    
    # Base scalping signals
    if prediction == 1 and confidence > 0.7:
        if confidence > 0.85 and signal_score > 8.5:
            signals.append("⚡ ULTRA SCALP BUY SIGNAL")
        elif confidence > 0.75 and signal_score > 7.5:
            signals.append("🎯 SCALP BUY SIGNAL")
        else:
            signals.append("🚀 QUICK BUY SIGNAL")
    elif prediction == 0 and confidence > 0.7:
        if confidence > 0.85 and signal_score > 8.5:
            signals.append("⚡ ULTRA SCALP SELL SIGNAL")
        elif confidence > 0.75 and signal_score > 7.5:
            signals.append("🎯 SCALP SELL SIGNAL")
        else:
            signals.append("🚀 QUICK SELL SIGNAL")
    
    # Timeframe-specific signals
    if timeframe == "1min":
        signals.append("⏱️ ULTRA-FAST SCALPING MODE")
        signals.append("🎯 Target: 3-5 pips | Hold: 30sec-2min")
    elif timeframe == "5min":
        signals.append("🚀 RAPID SCALPING MODE")
        signals.append("🎯 Target: 4-6 pips | Hold: 2-5min")
    elif timeframe == "15min":
        signals.append("📈 MOMENTUM SCALPING MODE")
        signals.append("🎯 Target: 5-8 pips | Hold: 5-15min")
    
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
    else:
        recommendation = "LOW CONFIDENCE - AVOID SCALPING"
        risk_level = "AVOID"
    
    # Scalping risk management signals
    signals.append("🔒 TIGHT STOP LOSSES ACTIVE")
    signals.append("💎 QUICK PROFIT TAKING")
    signals.append("📊 REAL-TIME MONITORING REQUIRED")
    
    return {
        'active_signals': signals,
        'trading_recommendation': recommendation,
        'signal_strength': 'ULTRA STRONG' if confidence >= 0.85 else 'STRONG' if confidence >= 0.75 else 'MODERATE' if confidence >= 0.70 else 'WEAK',
        'risk_level': risk_level
    }

def display_scalping_analysis_result(result: dict):
    """Display scalping analysis results"""
    
    try:
        # Safely get values with defaults
        prediction = result.get('prediction', 'UNKNOWN')
        symbol = result.get('symbol', 'UNKNOWN')
        timeframe = result.get('timeframe', 'UNKNOWN')
        confidence = result.get('confidence', 0)
        scalping_signals = result.get('scalping_signals', {})
        
        # Determine signal class based on confidence tier
        confidence_tier = result.get('confidence_tier', 'quick')
        signal_class = scalping_signals.get('signal_class', 'neutral-signal')
        
        with st.container():
            st.markdown(f"""
            <div class="{signal_class}">
                <h3>⚡ {symbol} Gold Scalping ({timeframe})</h3>
                <h4>🤖 AI Recommendation: {prediction}</h4>
                <p>🎯 Confidence: {confidence}% | Mode: {confidence_tier.upper().replace('_', ' ')}</p>
                <p>📊 <strong>SCALPING AI ACTIVE</strong> | Quick Execution Required</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Scalping Technical Analysis Section
        st.subheader("🔍 Scalping Technical Analysis")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            signal_score = result.get('signal_score', 0)
            max_score = result.get('max_score', 10)
            if signal_score is None or np.isnan(signal_score):
                signal_score = 0
            if max_score is None or np.isnan(max_score) or max_score == 0:
                max_score = 10
            st.metric("Scalping Score", f"{signal_score:.1f}/{max_score}")
        with col2:
            regression_slope = result.get('regression_slope', 0)
            if regression_slope is None or np.isnan(regression_slope):
                regression_slope = 0
            st.metric("Trend Strength", f"{regression_slope:.6f}")
        with col3:
            support_level = result.get('support_level', 'N/A')
            st.metric("Support", f"{support_level}")
        with col4:
            resistance_level = result.get('resistance_level', 'N/A')
            st.metric("Resistance", f"{resistance_level}")
        
        # Scalping Trend Analysis
        regression_slope = result.get('regression_slope', 0)
        if regression_slope is None or np.isnan(regression_slope):
            regression_slope = 0
            
        if regression_slope > 0.002:
            st.success("⚡ ULTRA STRONG UPTREND - Perfect for BUY Scalping")
        elif regression_slope > 0.001:
            st.success("📈 STRONG UPTREND - Good for BUY Scalping")
        elif regression_slope < -0.002:
            st.error("⚡ ULTRA STRONG DOWNTREND - Perfect for SELL Scalping")
        elif regression_slope < -0.001:
            st.error("📉 STRONG DOWNTREND - Good for SELL Scalping")
        else:
            st.info("➡️ SIDEWAYS MARKET - Range Scalping Only")
        
        # Trading Signals
        st.subheader("📢 Scalping Signals")
        
        signals = result.get('signals', {})
        active_signals = signals.get('active_signals', [])
        
        if active_signals:
            for signal in active_signals:
                if "BUY" in signal.upper() and "ULTRA" in signal.upper():
                    st.success(f"⚡ {signal}")
                elif "BUY" in signal.upper():
                    st.success(f"🎯 {signal}")
                elif "SELL" in signal.upper() and "ULTRA" in signal.upper():
                    st.error(f"⚡ {signal}")
                elif "SELL" in signal.upper():
                    st.error(f"🎯 {signal}")
                elif "SCALP" in signal.upper():
                    st.warning(f"🚀 {signal}")
                else:
                    st.info(f"📊 {signal}")
            
            st.info(f"**Recommendation:** {signals.get('trading_recommendation', 'No specific recommendation')}")
        else:
            st.info("No scalping signals generated")
        
        # Scalping Trading Plan
        st.subheader("💼 Scalping Trading Plan")
        
        trading_plan = result.get('trading_plan', {})
        with st.expander("Scalping Details", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.info(f"""
                **Position Sizing**
                - Trades: {trading_plan.get('recommended_trades', 'N/A')}
                - Stop Loss: {trading_plan.get('sl_pips', 'N/A')} pips
                - Take Profit: {trading_plan.get('tp_pips', 'N/A')} pips
                - R:R Ratio: {trading_plan.get('reward_risk_ratio', 'N/A')}:1
                - Hold Period: {trading_plan.get('hold_period', 'N/A')}
                - Type: {trading_plan.get('description', 'N/A')}
                """)
            
            with col2:
                st.info(f"""
                **Entry & Exit**
                - Take Profit: {trading_plan.get('take_profit', 'N/A')}
                - Stop Loss: {trading_plan.get('stop_loss', 'N/A')}
                - Risk Level: {signals.get('risk_level', 'N/A')}
                - Signal Strength: {signals.get('signal_strength', 'N/A')}
                """)
        
        # Probability Analysis
        st.subheader("📈 Scalping Probability")
        
        try:
            probabilities = result.get('probabilities', {})
            if 'buy' in probabilities and 'sell' in probabilities:
                buy_prob = probabilities['buy']
                sell_prob = probabilities['sell']
            elif 'buy_probability' in probabilities and 'sell_probability' in probabilities:
                buy_prob = probabilities['buy_probability']
                sell_prob = probabilities['sell_probability']
            else:
                buy_prob = confidence if prediction == 'BUY' else 100 - confidence
                sell_prob = 100 - confidence if prediction == 'BUY' else confidence
            
            # Ensure valid probabilities
            buy_prob = max(0, min(100, float(buy_prob))) if buy_prob is not None else 50
            sell_prob = max(0, min(100, float(sell_prob))) if sell_prob is not None else 50
            
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**BUY: {buy_prob:.1f}%**")
                st.progress(buy_prob / 100)
            with col2:
                st.write(f"**SELL: {sell_prob:.1f}%**")
                st.progress(sell_prob / 100)
                
        except Exception as e:
            st.warning(f"⚠️ Probability display issue: {str(e)}")
            col1, col2 = st.columns(2)
            with col1:
                st.write("**BUY: N/A**")
                st.progress(0.5)
            with col2:
                st.write("**SELL: N/A**")
                st.progress(0.5)
        
        # Scalping Strategy Components
        with st.expander("🎯 Scalping Strategy", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Scalping Rules**")
                st.write("⚡ Ultra-Fast Execution")
                st.write("🎯 Tight Stop Losses")
                st.write("💎 Quick Profit Taking")
                st.write("📊 Real-time Monitoring")
                st.write("🔒 Risk Management First")
                
            with col2:
                st.write("**Gold Scalping Tips**")
                st.write("• Trade during high volatility")
                st.write("• Focus on London/NY overlap")
                st.write("• Watch USD correlation")
                st.write("• Monitor economic news")
                st.write("• Use 1:1.5+ risk-reward")
        
        # Scalping Market Context
        with st.expander("🟡 Gold Scalping Context"):
            st.write("**Best Scalping Conditions:**")
            st.write("• High liquidity sessions (London/NY)")
            st.write("• Economic news releases")
            st.write("• Technical breakouts")
            st.write("• Low spread conditions")
            st.write("• Clear trend direction")
            
            st.write("**Scalping Timeframes:**")
            st.write("• 1min: Ultra-fast signals")
            st.write("• 5min: Rapid execution") 
            st.write("• 15min: Momentum plays")
        
        # Scalping Disclaimer
        st.warning("""
        **⚠️ SCALPING WARNING - HIGH RISK**
        Gold scalping requires constant monitoring and quick execution.
        Only trade with risk capital you can afford to lose.
        Past performance does not guarantee future results.
        Use proper risk management at all times.
        """)
    
    except Exception as e:
        st.error(f"Error displaying scalping results: {str(e)}")
        st.info("Please try the analysis again or check the input parameters.")

def main():
    """Main application function for Gold Scalping"""
    initialize_session_state()
    
    st.set_page_config(
        page_title="Gold Scalping AI Pro",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.markdown(MOBILE_CSS, unsafe_allow_html=True)
    st.markdown('<h1 class="main-header">⚡ Gold Scalping AI Pro</h1>', unsafe_allow_html=True)
    
    st.success("""
    **⚡ ULTRA-FAST SCALPING**: Specialized for quick gold trades
    **🎯 TIGHT STOPS**: 3-5 pip stops for 1min, 4-6 pip stops for 5min
    **🚀 RAPID EXECUTION**: Linear regression optimized for speed
    **💎 HIGH FREQUENCY**: Multiple trades per session
    **🔒 RISK MANAGED**: Proper position sizing for scalping
    """)
    
    # Scalping pairs display
    st.subheader("⚡ Gold Scalping Pairs")
    
    # Create dynamic columns based on number of pairs
    num_pairs = len(QUICK_PAIRS)
    quick_cols = st.columns(num_pairs)
    
    for i, pair in enumerate(QUICK_PAIRS):
        with quick_cols[i]:
            description = GOLD_PAIRS.get(pair, "Gold Pair")
            if st.button(f"{pair}\n{description}", use_container_width=True, key=f"scalp_{pair}_{i}"):
                st.session_state.symbol = pair
    
    # Sidebar for scalping inputs
    with st.sidebar:
        st.header("🔧 Scalping Parameters")
        
        symbol = st.selectbox(
            "Gold Pair",
            options=list(GOLD_PAIRS.keys()),
            index=list(GOLD_PAIRS.keys()).index(st.session_state.symbol) if st.session_state.symbol in GOLD_PAIRS else 0,
            key="scalp_symbol_select",
            format_func=lambda x: f"{x} - {GOLD_PAIRS[x]}"
        )
        
        timeframe = st.selectbox(
            "Scalping Timeframe", 
            options=SCALPING_TIMEFRAMES,
            index=SCALPING_TIMEFRAMES.index(st.session_state.timeframe) if st.session_state.timeframe in SCALPING_TIMEFRAMES else 1,
            key="scalp_timeframe_select"
        )
        
        st.subheader("Scalping Account Settings")
        account_balance = st.number_input("Balance ($)", value=5000, min_value=1000, step=1000, key="scalp_balance_input")
        risk_per_trade = st.slider("Risk per Trade (%)", 0.5, 2.0, 1.0, 0.1, key="scalp_risk_slider")
        
        st.markdown("---")
        st.success("⚡ **Ultra-Fast Scalping**")
        st.info("**🎯 Tight Stop Losses**")
        st.warning("**🚀 Quick Execution**")
        
        analyze_clicked = st.button("⚡ Analyze Scalping Opportunity", type="primary", use_container_width=True, key="scalp_analyze_button")
        
        # Update session state
        st.session_state.symbol = symbol
        st.session_state.timeframe = timeframe
    
    # Perform scalping analysis
    if analyze_clicked:
        symbol = st.session_state.symbol
        timeframe = st.session_state.timeframe
        
        if symbol and symbol in GOLD_PAIRS:
            result = perform_scalping_analysis(symbol, timeframe)
            
            if 'error' in result:
                st.error(f"❌ {result['error']}")
                st.info("💡 Please check your internet connection and try again.")
            else:
                # Store last analysis for potential re-use
                st.session_state.last_analysis = result
                
                # Display scalping analysis results
                display_scalping_analysis_result(result)
        else:
            st.error("⚠️ Please select a valid gold pair")
    
    # Display last analysis if available
    elif st.session_state.get('last_analysis') and not analyze_clicked:
        st.info("💡 Displaying last scalping analysis. Click 'Analyze Scalping Opportunity' for fresh signals.")
        display_scalping_analysis_result(st.session_state.last_analysis)
    
    # Scalping footer
    st.markdown(
        "<div style='text-align: center; color: #666; font-size: 0.8rem;'>"
        "⚡ Gold Scalping • 🎯 Tight Stops • 🚀 Quick Execution • 💎 High Frequency • ⚠️ High Risk"
        "</div>", 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"Scalping application error: {str(e)}")
        st.info("Please refresh the page and try again.")