"""
Layout components for the Dash application.
"""

import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.graph_objects as go


def create_parameter_controls():
    """Create the parameter control panel."""
    return dbc.Card([
        dbc.CardHeader("Simulation Parameters", className="py-2"),
        dbc.CardBody([
            # Mass controls
            html.Div([
                html.Label("Mass (kg):", className="form-label small"),
                dcc.Slider(
                    id='mass-slider',
                    min=0.1, max=10.0, step=0.1, value=2.0,
                    marks={i: str(i) for i in range(0, 11, 2)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='mass-input',
                    type='number',
                    value=2.0, min=0.1, max=10.0, step=0.1,
                    size="sm", className="mt-1"
                )
            ], className="mb-3"),
            
            # Angle controls
            html.Div([
                html.Label("Inclination Angle (°):", className="form-label small"),
                dcc.Slider(
                    id='angle-slider',
                    min=0, max=90, step=1, value=30,
                    marks={i: f"{i}°" for i in range(0, 91, 30)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='angle-input',
                    type='number',
                    value=30, min=0, max=90, step=1,
                    size="sm", className="mt-1"
                )
            ], className="mb-3"),
            
            # Plane length controls
            html.Div([
                html.Label("Plane Length (m):", className="form-label small"),
                dcc.Slider(
                    id='length-slider',
                    min=1, max=20, step=0.5, value=10,
                    marks={i: str(i) for i in range(0, 21, 10)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='length-input',
                    type='number',
                    value=10, min=1, max=20, step=0.5,
                    size="sm", className="mt-1"
                )
            ], className="mb-2")
        ], className="py-2")
    ], className="mb-2")


def create_external_forces_controls():
    """Create external forces control panel."""
    return dbc.Card([
        dbc.CardHeader("External Forces", className="py-2"),
        dbc.CardBody([
            # Force magnitude
            html.Div([
                html.Label("Force Magnitude (N):", className="form-label small"),
                dcc.Slider(
                    id='force-magnitude-slider',
                    min=0, max=50, step=1, value=0,
                    marks={i: str(i) for i in range(0, 51, 25)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='force-magnitude-input',
                    type='number',
                    value=0, min=0, max=50, step=1,
                    size="sm", className="mt-1"
                )
            ], className="mb-3"),
            
            # Force angle
            html.Div([
                html.Label("Force Angle (°):", className="form-label small"),
                html.Small("(0° = horizontal, 90° = vertical)", className="text-muted d-block"),
                dcc.Slider(
                    id='force-angle-slider',
                    min=-90, max=90, step=5, value=0,
                    marks={i: f"{i}°" for i in range(-90, 91, 45)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='force-angle-input',
                    type='number',
                    value=0, min=-90, max=90, step=5,
                    size="sm", className="mt-1"
                )
            ], className="mb-2")
        ], className="py-2")
    ], className="mb-2")


def create_display_options():
    """Create display options panel."""
    return dbc.Card([
        dbc.CardHeader("Display Options", className="py-2"),
        dbc.CardBody([
            dbc.Checklist(
                options=[
                    {"label": "Show Force Vectors", "value": "show_forces"},
                    {"label": "Show Motion Plots", "value": "show_motion"},
                    {"label": "Show Physics Summary", "value": "show_summary"}
                ],
                value=["show_forces", "show_motion", "show_summary"],
                id="display-options",
                inline=False,
                className="small"
            )
        ], className="py-2")
    ], className="mb-2")


def create_friction_controls():
    """Create friction control panel."""
    return dbc.Card([
        dbc.CardHeader("Friction & Control", className="py-2"),
        dbc.CardBody([
            # Friction coefficient
            html.Div([
                html.Label("Friction Coefficient:", className="form-label small"),
                dcc.Slider(
                    id='friction-slider',
                    min=0, max=1.0, step=0.01, value=0.1,
                    marks={i/10: f"{i/10:.1f}" for i in range(0, 11, 5)},
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dbc.Input(
                    id='friction-input',
                    type='number',
                    value=0.1, min=0, max=1.0, step=0.01,
                    size="sm", className="mt-1"
                )
            ], className="mb-3"),
            
            # Control buttons
            html.Div([
                dbc.ButtonGroup([
                    dbc.Button("Reset", id="reset-button", color="warning", size="sm"),
                    dbc.Button("Animate", id="animate-button", color="success", size="sm")
                ], className="d-grid gap-1 w-100")
            ])
        ], className="py-2")
    ], className="mb-2")


def create_equations_panel():
    """Create the live equations display panel."""
    return dbc.Card([
        dbc.CardHeader("Force Equations (Live Values)", className="py-2"),
        dbc.CardBody([
            html.Div(id='equations-display', className="equations-container-compact")
        ], className="py-2")
    ], className="mb-2")


def create_main_layout():
    """Create the main application layout."""
    return dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                html.H1("Inclined Plane Physics Simulation", className="text-center mb-3"),
                html.Hr()
            ])
        ]),
        
        # Main content
        dbc.Row([
            # Left column - Basic Parameters
            dbc.Col([
                create_parameter_controls(),
                create_external_forces_controls()
            ], width=3),
            
            # Middle column - Main plot
            dbc.Col([
                dcc.Graph(
                    id='plane-plot',
                    config={'displayModeBar': True, 'displaylogo': False}
                )
            ], width=6),
            
            # Right column - Equations and Controls
            dbc.Col([
                create_equations_panel(),
                create_friction_controls(),
                create_display_options()
            ], width=3)
        ]),
        
        # Bottom row - Secondary plots
        dbc.Row([
            dbc.Col([
                # Secondary plots row
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(
                            id='motion-plot',
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ], width=8),
                    dbc.Col([
                        dcc.Graph(
                            id='summary-table',
                            config={'displayModeBar': False, 'displaylogo': False}
                        )
                    ], width=4)
                ], className="mt-2")
            ], width=12)
        ], className="mt-2"),
        
        # Footer
        dbc.Row([
            dbc.Col([
                html.Hr(),
                html.P([
                    "Interactive physics simulation demonstrating motion on an inclined plane. ",
                    "Adjust parameters using sliders or text inputs to see real-time changes in forces and motion."
                ], className="text-muted text-center small")
            ])
        ], className="mt-4"),
        
        # Hidden div to store animation state
        html.Div(id='animation-state', style={'display': 'none'}),
        dcc.Interval(id='animation-interval', interval=100, n_intervals=0, disabled=True)
        
    ], fluid=True)


def get_callback_inputs():
    """Get all input components for callbacks."""
    return [
        Input('mass-slider', 'value'),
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
        Input('display-options', 'value'),
        Input('reset-button', 'n_clicks'),
        Input('animate-button', 'n_clicks')
    ]


def get_callback_outputs():
    """Get all output components for callbacks."""
    return [
        Output('plane-plot', 'figure'),
        Output('motion-plot', 'figure'),
        Output('summary-table', 'figure'),
        Output('equations-display', 'children'),
        Output('mass-slider', 'value'),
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
        Output('force-angle-input', 'value')
    ]
