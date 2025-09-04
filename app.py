#!/usr/bin/env python3
"""
Main Dash application for the inclined plane simulation.
"""

import dash
from dash import dcc, html, Input, Output, State, callback
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import numpy as np

# Import our custom modules
from src.physics import InclinedPlanePhysics
from src.visualization import InclinedPlaneVisualizer
from src.layout import create_main_layout


# Initialize the Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Inclined Plane Simulation"

# Initialize physics and visualization objects
physics = InclinedPlanePhysics()
visualizer = InclinedPlaneVisualizer()

# Set the app layout
app.layout = create_main_layout()


# Callback to sync sliders and inputs
@app.callback(
    [Output('mass-slider', 'value'),
     Output('mass-input', 'value'),
     Output('angle-slider', 'value'),
     Output('angle-input', 'value'),
     Output('length-slider', 'value'),
     Output('length-input', 'value'),
     Output('friction-slider', 'value'),
     Output('friction-input', 'value'),
     Output('force-magnitude-slider', 'value'),
     Output('force-magnitude-input', 'value'),
     Output('force-angle-slider', 'value'),
     Output('force-angle-input', 'value')],
    [Input('mass-slider', 'value'),
     Input('mass-input', 'value'),
     Input('angle-slider', 'value'),
     Input('angle-input', 'value'),
     Input('length-slider', 'value'),
     Input('length-input', 'value'),
     Input('friction-slider', 'value'),
     Input('friction-input', 'value'),
     Input('force-magnitude-slider', 'value'),
     Input('force-magnitude-input', 'value'),
     Input('force-angle-slider', 'value'),
     Input('force-angle-input', 'value'),
     Input('reset-button', 'n_clicks')],
    prevent_initial_call=False
)
def sync_inputs(mass_slider, mass_input, angle_slider, angle_input,
                length_slider, length_input, friction_slider, friction_input,
                force_magnitude_slider, force_magnitude_input,
                force_angle_slider, force_angle_input,
                reset_clicks):
    """Synchronize slider and input values."""
    
    ctx = dash.callback_context
    
    # Handle reset button
    if ctx.triggered and 'reset-button' in ctx.triggered[0]['prop_id']:
        return 2.0, 2.0, 30, 30, 10, 10, 0.1, 0.1, 0, 0, 0, 0
    
    # Determine which input triggered the callback
    if not ctx.triggered:
        # Initial load
        return (mass_slider, mass_input, angle_slider, angle_input, 
                length_slider, length_input, friction_slider, friction_input,
                force_magnitude_slider, force_magnitude_input,
                force_angle_slider, force_angle_input)
    
    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    # Sync the corresponding pairs
    if trigger_id == 'mass-slider':
        mass_input = mass_slider
    elif trigger_id == 'mass-input':
        mass_slider = mass_input
    elif trigger_id == 'angle-slider':
        angle_input = angle_slider
    elif trigger_id == 'angle-input':
        angle_slider = angle_input
    elif trigger_id == 'length-slider':
        length_input = length_slider
    elif trigger_id == 'length-input':
        length_slider = length_input
    elif trigger_id == 'friction-slider':
        friction_input = friction_slider
    elif trigger_id == 'friction-input':
        friction_slider = friction_input
    elif trigger_id == 'force-magnitude-slider':
        force_magnitude_input = force_magnitude_slider
    elif trigger_id == 'force-magnitude-input':
        force_magnitude_slider = force_magnitude_input
    elif trigger_id == 'force-angle-slider':
        force_angle_input = force_angle_slider
    elif trigger_id == 'force-angle-input':
        force_angle_slider = force_angle_input
    
    return (mass_slider, mass_input, angle_slider, angle_input,
            length_slider, length_input, friction_slider, friction_input,
            force_magnitude_slider, force_magnitude_input,
            force_angle_slider, force_angle_input)


# Main callback to update all plots
@app.callback(
    [Output('plane-plot', 'figure'),
     Output('motion-plot', 'figure'),
     Output('summary-table', 'figure'),
     Output('equations-display', 'children')],
    [Input('mass-slider', 'value'),
     Input('angle-slider', 'value'),
     Input('length-slider', 'value'),
     Input('friction-slider', 'value'),
     Input('force-magnitude-slider', 'value'),
     Input('force-angle-slider', 'value'),
     Input('display-options', 'value')],
    prevent_initial_call=False
)
def update_plots(mass, angle, length, friction, force_magnitude, force_angle, display_options):
    """Update all plots based on current parameters."""
    
    # Ensure we have valid values
    mass = max(0.1, mass or 2.0)
    angle = max(0, min(90, angle or 30))
    length = max(1, length or 10)
    friction = max(0, min(1, friction or 0.1))
    force_magnitude = force_magnitude or 0
    force_angle = force_angle or 0
    display_options = display_options or []
    
    # Create main plane plot
    show_forces = 'show_forces' in display_options
    plane_fig = visualizer.create_plane_plot(
        mass, angle, length, force_magnitude, force_angle, friction, show_forces
    )
    
    # Create motion plot if requested
    if 'show_motion' in display_options:
        motion_fig = visualizer.create_motion_plot(
            mass, angle, length, force_magnitude, force_angle, friction
        )
    else:
        motion_fig = go.Figure()
        motion_fig.add_annotation(
            text="Motion plots disabled",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=16, color="gray")
        )
        motion_fig.update_layout(
            title="Motion Analysis (Disabled)",
            xaxis=dict(showgrid=False, showticklabels=False),
            yaxis=dict(showgrid=False, showticklabels=False)
        )
    
    # Create summary table if requested
    if 'show_summary' in display_options:
        summary_fig = visualizer.create_force_summary_table(
            mass, angle, force_magnitude, force_angle, friction
        )
    else:
        summary_fig = go.Figure()
        summary_fig.add_annotation(
            text="Summary disabled",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=14, color="gray")
        )
        summary_fig.update_layout(
            title="Physics Summary (Disabled)",
            xaxis=dict(showgrid=False, showticklabels=False),
            yaxis=dict(showgrid=False, showticklabels=False)
        )
    
    # Create live equations display
    equations_display = visualizer.create_equations_display(
        mass, angle, friction, force_magnitude, force_angle
    )
    
    return plane_fig, motion_fig, summary_fig, equations_display


# Animation callback (placeholder for future implementation)
@app.callback(
    Output('animation-state', 'children'),
    [Input('animate-button', 'n_clicks')],
    prevent_initial_call=True
)
def handle_animation(n_clicks):
    """Handle animation button click."""
    if n_clicks:
        # Placeholder for animation logic
        return f"Animation clicked {n_clicks} times"
    return ""


# Export callback (placeholder for future implementation)
@app.callback(
    Output('export-button', 'disabled'),
    [Input('export-button', 'n_clicks')],
    [State('mass-slider', 'value'),
     State('angle-slider', 'value'),
     State('length-slider', 'value'),
     State('friction-slider', 'value'),
     State('force-parallel-slider', 'value'),
     State('force-perpendicular-slider', 'value')],
    prevent_initial_call=True
)
def handle_export(n_clicks, mass, angle, length, friction, force_parallel, force_perpendicular):
    """Handle export button click."""
    if n_clicks:
        # Here you could implement data export functionality
        # For now, just return the button state
        print(f"Export requested with parameters: mass={mass}, angle={angle}, length={length}")
        return False
    return False


if __name__ == '__main__':
    print("Starting Inclined Plane Simulation...")
    print("Open your browser and navigate to: http://localhost:8050")
    app.run(debug=True, host='0.0.0.0', port=8050)
