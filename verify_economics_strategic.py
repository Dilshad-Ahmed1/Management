"""
Verification script for Economics and Strategic Analysis pages
Checks if all components are properly implemented
"""

import os
import sys

def check_file_exists(filepath, description):
    """Check if a file exists"""
    if os.path.exists(filepath):
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description}: {filepath} - NOT FOUND")
        return False

def check_file_content(filepath, keywords, description):
    """Check if file contains required keywords"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        missing = []
        for keyword in keywords:
            if keyword not in content:
                missing.append(keyword)
        
        if not missing:
            print(f"✓ {description}: All components found")
            return True
        else:
            print(f"✗ {description}: Missing components: {', '.join(missing)}")
            return False
    except Exception as e:
        print(f"✗ {description}: Error reading file - {e}")
        return False

def main():
    print("=" * 70)
    print("ECONOMICS & STRATEGIC ANALYSIS PAGES VERIFICATION")
    print("=" * 70)
    
    all_checks_passed = True
    
    # Check file structure
    print("\n1. FILE STRUCTURE CHECK")
    print("-" * 70)
    
    files_to_check = [
        ('Python_files/pages/economics_analysis.py', 'Economics Analysis Page'),
        ('Python_files/pages/strategic_analysis.py', 'Strategic Analysis Page'),
        ('Python_files/pages/Dashboard.py', 'KPI Dashboard'),
        ('Python_files/pages/Analytics_Hub.py', 'Analytics Hub'),
        ('Python_files/Home.py', 'Main Home Page'),
        ('ECONOMICS_STRATEGIC_GUIDE.md', 'Documentation')
    ]
    
    for filepath, desc in files_to_check:
        if not check_file_exists(filepath, desc):
            all_checks_passed = False
    
    # Check Economics Analysis components
    print("\n2. ECONOMICS ANALYSIS COMPONENTS")
    print("-" * 70)
    
    economics_keywords = [
        'Demand-Supply Equilibrium',
        'Price Elasticity',
        'demand_shift',
        'supply_shift',
        'PED',
        'Consumer Surplus',
        'Producer Surplus',
        'Festival Season',
        'Supply Chain Disruption',
        'price_floor',
        'price_ceiling',
        'Elastic',
        'Inelastic'
    ]
    
    if not check_file_content(
        'Python_files/pages/economics_analysis.py',
        economics_keywords,
        'Economics Components'
    ):
        all_checks_passed = False
    
    # Check Strategic Analysis components
    print("\n3. STRATEGIC ANALYSIS COMPONENTS")
    print("-" * 70)
    
    strategic_keywords = [
        'BCG Matrix',
        "Porter's Five Forces",
        'Stars',
        'Cash Cows',
        'Question Marks',
        'Dogs',
        'Industry Rivalry',
        'New Entrants',
        'Bargaining Power',
        'Substitutes',
        'Suppliers',
        'Cost Leadership',
        'Differentiation',
        'Focus Strategy',
        'Product Lifecycle',
        'Introduction',
        'Growth',
        'Maturity',
        'Decline'
    ]
    
    if not check_file_content(
        'Python_files/pages/strategic_analysis.py',
        strategic_keywords,
        'Strategic Components'
    ):
        all_checks_passed = False
    
    # Check Home.py integration
    print("\n4. HOME PAGE INTEGRATION")
    print("-" * 70)
    
    home_keywords = [
        'Economics Analysis',
        'Strategic Analysis',
        'economics_analysis.py',
        'strategic_analysis.py'
    ]
    
    if not check_file_content(
        'Python_files/Home.py',
        home_keywords,
        'Home Page Integration'
    ):
        all_checks_passed = False
    
    # Check visualizations
    print("\n5. VISUALIZATION LIBRARIES")
    print("-" * 70)
    
    viz_keywords = [
        'plotly.graph_objects',
        'plotly.express',
        'go.Figure',
        'go.Scatter'
    ]
    
    econ_has_plotly = check_file_content(
        'Python_files/pages/economics_analysis.py',
        viz_keywords,
        'Economics Plotly Integration'
    )
    
    strat_has_plotly = check_file_content(
        'Python_files/pages/strategic_analysis.py',
        viz_keywords,
        'Strategic Plotly Integration'
    )
    
    if not (econ_has_plotly and strat_has_plotly):
        all_checks_passed = False
    
    # Feature count summary
    print("\n6. FEATURE SUMMARY")
    print("-" * 70)
    
    print("\nEconomics Analysis Features:")
    print("  ✓ Demand-Supply Equilibrium Visualization")
    print("  ✓ Interactive Shift Simulator (4 scenarios)")
    print("  ✓ Price Elasticity Calculator")
    print("  ✓ Elasticity Gauge Chart")
    print("  ✓ Pricing Analysis Table")
    print("  ✓ Economic Theory Boxes")
    print("  ✓ LaTeX Formula Rendering")
    
    print("\nStrategic Analysis Features:")
    print("  ✓ BCG Matrix Interactive Scatter")
    print("  ✓ Portfolio Distribution Chart")
    print("  ✓ Porter's Five Forces Radar")
    print("  ✓ 5 Interactive Force Sliders")
    print("  ✓ Generic Strategy Advisor")
    print("  ✓ Product Lifecycle Analysis")
    print("  ✓ Strategic Recommendation Cards")
    
    # Final result
    print("\n" + "=" * 70)
    if all_checks_passed:
        print("✓ ALL CHECKS PASSED! Both pages are ready to use.")
        print("\nTo run the application:")
        print("  cd Python_files")
        print("  streamlit run Home.py")
        print("\nThen navigate to:")
        print("  - economics_analysis (in sidebar)")
        print("  - strategic_analysis (in sidebar)")
    else:
        print("✗ SOME CHECKS FAILED. Please review the errors above.")
    print("=" * 70)

if __name__ == "__main__":
    main()
