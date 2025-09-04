"""
Visualization functions for the inclined plane simulation.
"""

import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from typing import Dict, List, Tuple
from dash import html
import dash_bootstrap_components as dbc
from .physics import InclinedPlanePhysics


class InclinedPlaneVisualizer:
    """Class to handle all visualization for the inclined plane simulation."""
    
    def __init__(self):
        """Initialize the visualizer."""
        self.physics = InclinedPlanePhysics()
    
    def create_plane_plot(self, mass: float, angle_degrees: float, plane_length: float,
                         external_force_magnitude: float = 0.0,
                         external_force_angle: float = 0.0,
                         friction_coefficient: float = 0.0,
                         show_forces: bool = True) -> go.Figure:
        """
        Create the main inclined plane visualization.
        
        Args:
            mass (float): Mass of the object in kg
            angle_degrees (float): Inclination angle in degrees
            plane_length (float): Length of the plane in meters
            external_force_magnitude (float): Magnitude of external force
            external_force_angle (float): Angle of external force in degrees
            friction_coefficient (float): Coefficient of friction
            show_forces (bool): Whether to show force vectors
            
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        # Get plane coordinates
        plane_x, plane_y = self.physics.get_plane_coordinates(angle_degrees, plane_length)
        
        # Add the inclined plane
        fig.add_trace(go.Scatter(
            x=plane_x, y=plane_y,
            mode='lines',
            line=dict(color='brown', width=8),
            name='Inclined Plane',
            hoverinfo='skip'
        ))
        
        # Add ground line
        ground_x = [plane_x[1] - 0.5, plane_x[1] + 0.5]
        ground_y = [plane_y[1], plane_y[1]]
        fig.add_trace(go.Scatter(
            x=ground_x, y=ground_y,
            mode='lines',
            line=dict(color='gray', width=4),
            name='Ground',
            hoverinfo='skip'
        ))
        
        # Calculate object position (start at top of plane)
        object_x, object_y = self.physics.get_object_coordinates(0, angle_degrees, plane_length)
        
        # Add the mass object
        fig.add_trace(go.Scatter(
            x=[object_x], y=[object_y],
            mode='markers',
            marker=dict(
                size=max(15, min(30, mass * 2)),  # Scale size with mass
                color='red',
                symbol='square',
                line=dict(color='darkred', width=2)
            ),
            name=f'Mass ({mass} kg)',
            hovertemplate=f'Mass: {mass} kg<br>Position: ({object_x:.2f}, {object_y:.2f})<extra></extra>'
        ))
        
        # Add force vectors if requested
        if show_forces:
            forces = self.physics.calculate_forces(
                mass, angle_degrees, external_force_magnitude, 
                external_force_angle, friction_coefficient
            )
            self._add_force_vectors(fig, object_x, object_y, forces, angle_degrees)
        
        # Update layout
        fig.update_layout(
            title=f'Inclined Plane Simulation - Angle: {angle_degrees:.1f}°, Mass: {mass:.1f} kg',
            xaxis_title='Distance (m)',
            yaxis_title='Height (m)',
            showlegend=True,
            width=800,
            height=600,
            xaxis=dict(
                scaleanchor="y",
                scaleratio=1,
                range=[-1, plane_length * np.cos(np.radians(angle_degrees)) + 1]
            ),
            yaxis=dict(
                range=[-plane_length * np.sin(np.radians(angle_degrees)) - 1, 1]
            ),
            plot_bgcolor='lightblue',
            paper_bgcolor='white'
        )
        
        return fig
    
    def _add_force_vectors(self, fig: go.Figure, object_x: float, object_y: float,
                          forces: Dict[str, float], angle_degrees: float):
        """Add force vectors to the plot with improved scaling and positioning."""
        angle_rad = forces['angle_rad']
        
        # Dynamic scale factor based on plane length and force magnitudes
        max_force = max(forces['weight'], forces['normal_force'], abs(forces['net_force_parallel']))
        base_scale = 1.2  # Base scale for visibility
        scale_factor = base_scale / max_force if max_force > 0 else 0.1
        
        # Minimum arrow length for visibility
        min_arrow_length = 0.8
        
        # Weight vector (vertical downward) - Blue
        if forces['weight'] > 0:
            arrow_length = max(forces['weight'] * scale_factor, min_arrow_length)
            fig.add_annotation(
                x=object_x, y=object_y,
                ax=object_x, ay=object_y - arrow_length,
                xref='x', yref='y', axref='x', ayref='y',
                arrowhead=2, arrowsize=1.5, arrowwidth=3, arrowcolor='blue',
                text=f"W = {forces['weight']:.1f} N",
                showarrow=True,
                bgcolor="rgba(255, 255, 255, 0.9)",
                bordercolor="blue",
                borderwidth=1,
                font=dict(size=10, color="blue"),
                standoff=10
            )
        
        # Normal force (perpendicular to plane, outward) - Green
        if forces['normal_force'] > 0:
            arrow_length = max(forces['normal_force'] * scale_factor, min_arrow_length)
            normal_x = object_x + arrow_length * np.sin(angle_rad)
            normal_y = object_y + arrow_length * np.cos(angle_rad)
            
            fig.add_annotation(
                x=object_x, y=object_y,
                ax=normal_x, ay=normal_y,
                xref='x', yref='y', axref='x', ayref='y',
                arrowhead=2, arrowsize=1.5, arrowwidth=3, arrowcolor='green',
                text=f"N = {forces['normal_force']:.1f} N",
                showarrow=True,
                bgcolor="rgba(255, 255, 255, 0.9)",
                bordercolor="green",
                borderwidth=1,
                font=dict(size=10, color="green"),
                standoff=15
            )
        
        # Net force parallel to plane - Red/Orange
        if abs(forces['net_force_parallel']) > 0.1:
            arrow_length = max(abs(forces['net_force_parallel']) * scale_factor, min_arrow_length)
            direction = 1 if forces['net_force_parallel'] > 0 else -1
            
            parallel_x = object_x + direction * arrow_length * np.cos(angle_rad)
            parallel_y = object_y - direction * arrow_length * np.sin(angle_rad)
            
            color = 'red' if forces['net_force_parallel'] > 0 else 'orange'
            fig.add_annotation(
                x=object_x, y=object_y,
                ax=parallel_x, ay=parallel_y,
                xref='x', yref='y', axref='x', ayref='y',
                arrowhead=2, arrowsize=1.5, arrowwidth=3, arrowcolor=color,
                text=f"F_net = {forces['net_force_parallel']:.1f} N",
                showarrow=True,
                bgcolor="rgba(255, 255, 255, 0.9)",
                bordercolor=color,
                borderwidth=1,
                font=dict(size=10, color=color),
                standoff=12
            )
        
        # Friction force (if significant) - Purple
        if forces['friction_force'] > 0.1:
            arrow_length = max(forces['friction_force'] * scale_factor, min_arrow_length * 0.7)
            # Friction opposes motion, so it points up the plane
            friction_x = object_x - arrow_length * np.cos(angle_rad)
            friction_y = object_y + arrow_length * np.sin(angle_rad)
            
            fig.add_annotation(
                x=object_x, y=object_y,
                ax=friction_x, ay=friction_y,
                xref='x', yref='y', axref='x', ayref='y',
                arrowhead=2, arrowsize=1.2, arrowwidth=2, arrowcolor='purple',
                text=f"f = {forces['friction_force']:.1f} N",
                showarrow=True,
                bgcolor="rgba(255, 255, 255, 0.9)",
                bordercolor="purple",
                borderwidth=1,
                font=dict(size=9, color="purple"),
                standoff=8
            )
    
    def create_motion_plot(self, mass: float, angle_degrees: float, plane_length: float,
                          external_force_magnitude: float = 0.0,
                          external_force_angle: float = 0.0,
                          friction_coefficient: float = 0.0) -> go.Figure:
        """
        Create motion plots showing position and velocity over time.
        
        Returns:
            Plotly figure with subplots for position and velocity
        """
        # Calculate motion
        time_array, position_array, velocity_array = self.physics.calculate_motion(
            mass, angle_degrees, plane_length, external_force_magnitude,
            external_force_angle, friction_coefficient
        )
        
        # Create subplots
        from plotly.subplots import make_subplots
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Position vs Time', 'Velocity vs Time'),
            vertical_spacing=0.12
        )
        
        # Position plot
        fig.add_trace(
            go.Scatter(
                x=time_array, y=position_array,
                mode='lines',
                name='Position',
                line=dict(color='blue', width=2),
                hovertemplate='Time: %{x:.2f} s<br>Position: %{y:.2f} m<extra></extra>'
            ),
            row=1, col=1
        )
        
        # Velocity plot
        fig.add_trace(
            go.Scatter(
                x=time_array, y=velocity_array,
                mode='lines',
                name='Velocity',
                line=dict(color='red', width=2),
                hovertemplate='Time: %{x:.2f} s<br>Velocity: %{y:.2f} m/s<extra></extra>'
            ),
            row=2, col=1
        )
        
        # Update layout
        fig.update_xaxes(title_text="Time (s)", row=2, col=1)
        fig.update_yaxes(title_text="Position (m)", row=1, col=1)
        fig.update_yaxes(title_text="Velocity (m/s)", row=2, col=1)
        
        fig.update_layout(
            title='Motion Analysis',
            height=500,
            showlegend=False
        )
        
        return fig
    
    def create_force_summary_table(self, mass: float, angle_degrees: float,
                                  external_force_magnitude: float = 0.0,
                                  external_force_angle: float = 0.0,
                                  friction_coefficient: float = 0.0) -> go.Figure:
        """Create a table summarizing all forces and calculations."""
        forces = self.physics.calculate_forces(
            mass, angle_degrees, external_force_magnitude,
            external_force_angle, friction_coefficient
        )
        
        # Prepare data for table
        parameters = [
            'Mass (kg)',
            'Angle (°)',
            'Weight (N)',
            'Gravity Component ∥ (N)',
            'Gravity Component ⊥ (N)',
            'Normal Force (N)',
            'Friction Force (N)',
            'External Force ∥ (N)',
            'External Force ⊥ (N)',
            'Net Force ∥ (N)',
            'Acceleration (m/s²)'
        ]
        
        values = [
            f"{mass:.2f}",
            f"{angle_degrees:.1f}",
            f"{forces['weight']:.2f}",
            f"{forces['force_parallel_gravity']:.2f}",
            f"{forces['force_perpendicular_gravity']:.2f}",
            f"{forces['normal_force']:.2f}",
            f"{forces['friction_force']:.2f}",
            f"{forces['external_force_parallel']:.2f}",
            f"{forces['external_force_perpendicular']:.2f}",
            f"{forces['net_force_parallel']:.2f}",
            f"{forces['acceleration']:.3f}"
        ]
        
        fig = go.Figure(data=[go.Table(
            header=dict(values=['Parameter', 'Value'],
                       fill_color='paleturquoise',
                       align='left',
                       font=dict(size=12, color='black')),
            cells=dict(values=[parameters, values],
                      fill_color='lavender',
                      align='left',
                      font=dict(size=11, color='black'))
        )])
        
        fig.update_layout(
            title='Physics Summary',
            height=400,
            margin=dict(l=0, r=0, t=40, b=0)
        )
        
        return fig
    
    def create_equations_display(self, mass: float, angle_degrees: float, 
                               friction_coefficient: float = 0.0,
                               external_force_magnitude: float = 0.0,
                               external_force_angle: float = 0.0) -> list:
        """
        Create the live equations display with real-time values.
        
        Args:
            mass (float): Mass of the object in kg
            angle_degrees (float): Inclination angle in degrees
            friction_coefficient (float): Coefficient of friction
            external_force_magnitude (float): Magnitude of external force
            external_force_angle (float): Angle of external force in degrees
            
        Returns:
            List of HTML components for equations display
        """
        # Calculate forces
        forces = self.physics.calculate_forces(
            mass, angle_degrees, external_force_magnitude,
            external_force_angle, friction_coefficient
        )
        
        # Convert angle to radians for display
        angle_rad = np.radians(angle_degrees)
        g = 9.81
        
        equations = [
            # Weight force
            html.Div([
                html.H6("Weight Force:", className="text-primary mb-2"),
                html.P([
                    "W = mg = ",
                    html.Span(f"{mass:.1f}", className="text-success fw-bold"),
                    " × ",
                    html.Span(f"{g:.2f}", className="text-success fw-bold"),
                    " = ",
                    html.Span(f"{forces['weight']:.2f} N", className="text-danger fw-bold")
                ], className="mb-3")
            ]),
            
            # Weight components
            html.Div([
                html.H6("Weight Components:", className="text-primary mb-2"),
                html.P([
                    "W∥ = W sin(θ) = ",
                    html.Span(f"{forces['weight']:.2f}", className="text-success fw-bold"),
                    " × sin(",
                    html.Span(f"{angle_degrees:.1f}°", className="text-success fw-bold"),
                    ") = ",
                    html.Span(f"{forces['force_parallel_gravity']:.2f} N", className="text-danger fw-bold")
                ], className="mb-2"),
                html.P([
                    "W⊥ = W cos(θ) = ",
                    html.Span(f"{forces['weight']:.2f}", className="text-success fw-bold"),
                    " × cos(",
                    html.Span(f"{angle_degrees:.1f}°", className="text-success fw-bold"),
                    ") = ",
                    html.Span(f"{forces['force_perpendicular_gravity']:.2f} N", className="text-danger fw-bold")
                ], className="mb-3")
            ]),
            
            # Normal force
            html.Div([
                html.H6("Normal Force:", className="text-primary mb-2"),
                html.P([
                    "N = W⊥ - F⊥ = ",
                    html.Span(f"{forces['force_perpendicular_gravity']:.2f}", className="text-success fw-bold"),
                    " - ",
                    html.Span(f"{forces['external_force_perpendicular']:.2f}", className="text-success fw-bold"),
                    " = ",
                    html.Span(f"{forces['normal_force']:.2f} N", className="text-danger fw-bold")
                ], className="mb-3")
            ]),
            
            # Friction force
            html.Div([
                html.H6("Friction Force:", className="text-primary mb-2"),
                html.P([
                    "f = μN = ",
                    html.Span(f"{friction_coefficient:.3f}", className="text-success fw-bold"),
                    " × ",
                    html.Span(f"{forces['normal_force']:.2f}", className="text-success fw-bold"),
                    " = ",
                    html.Span(f"{forces['friction_force']:.2f} N", className="text-danger fw-bold")
                ], className="mb-3")
            ]),
            
            # Net force
            html.Div([
                html.H6("Net Force (Parallel):", className="text-primary mb-2"),
                html.P([
                    "F_net = W∥ + F∥ - f = ",
                    html.Span(f"{forces['force_parallel_gravity']:.2f}", className="text-success fw-bold"),
                    " + ",
                    html.Span(f"{forces['external_force_parallel']:.2f}", className="text-success fw-bold"),
                    " - ",
                    html.Span(f"{forces['friction_force']:.2f}", className="text-success fw-bold"),
                    " = ",
                    html.Span(f"{forces['net_force_parallel']:.2f} N", className="text-danger fw-bold")
                ], className="mb-3")
            ]),
            
            # Acceleration
            html.Div([
                html.H6("Acceleration:", className="text-primary mb-2"),
                html.P([
                    "a = F_net / m = ",
                    html.Span(f"{forces['net_force_parallel']:.2f}", className="text-success fw-bold"),
                    " / ",
                    html.Span(f"{mass:.1f}", className="text-success fw-bold"),
                    " = ",
                    html.Span(f"{forces['acceleration']:.3f} m/s²", className="text-danger fw-bold")
                ], className="mb-3")
            ])
        ]
        
        return equations
