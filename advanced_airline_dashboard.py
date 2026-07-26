import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc, callback, Output, Input
import dash_bootstrap_components as dbc

df = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv',
    encoding='ISO-8859-1',
    dtype={'Div1Airport': str, 'Div1TailNum': str, 'Div2Airport': str, 'Div2TailNum': str}
)

data = df.sample(n=2000, random_state=42)

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

card_style = {'padding': '20px', 'margin': '10px', 'border-radius': '10px', 'box-shadow': '0 4px 6px rgba(0,0,0,0.1)'}

stats = {
    'Total Flights': f"{len(data):,}",
    'Avg Dep Delay': f"{data['DepDelay'].mean():.1f} min",
    'Avg Arr Delay': f"{data['ArrDelay'].mean():.1f} min",
    'Unique Carriers': str(data['Carrier'].nunique())
}

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1('✈ Airline Performance Dashboard', className='text-center text-primary mb-4'), width=12)
    ]),
    
    dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H4(k, className='card-title text-muted'),
                html.H2(v, className='card-text text-primary')
            ])
        ], color='light', outline=True, style=card_style), width=3) for k, v in stats.items()
    ]),
    
    dbc.Row([
        dbc.Col([
            html.H4('Carrier Performance', className='text-center'),
            dcc.Dropdown(
                id='carrier-selector',
                options=[{'label': c, 'value': c} for c in sorted(data['Carrier'].unique())],
                value=data['Carrier'].unique()[0],
                multi=True
            ),
            dcc.Graph(id='carrier-chart')
        ], width=6, style=card_style),
        
        dbc.Col([
            html.H4('Delay Analysis by Carrier', className='text-center'),
            dcc.Graph(id='delay-chart', figure=go.Figure(data=[
                go.Bar(name='DepDelay', x=data.groupby('Carrier')['DepDelay'].mean().index, y=data.groupby('Carrier')['DepDelay'].mean().values, marker_color='#3498db'),
                go.Bar(name='ArrDelay', x=data.groupby('Carrier')['ArrDelay'].mean().index, y=data.groupby('Carrier')['ArrDelay'].mean().values, marker_color='#e74c3c')
            ]).update_layout(barmode='group', template='plotly_white', height=400))
        ], width=6, style=card_style)
    ]),
    
    dbc.Row([
        dbc.Col([
            html.H4('Flight Distribution by Distance', className='text-center'),
            dcc.Graph(figure=px.histogram(data, x='Distance', nbins=30, color_discrete_sequence=['#2ecc71'])
                     .update_layout(template='plotly_white', height=400))
        ], width=4, style=card_style),
        
        dbc.Col([
            html.H4('Top 10 Routes by Flight Count', className='text-center'),
            dcc.Graph(figure=px.bar(
                data.groupby(['OriginCityName', 'DestCityName']).size().reset_index(name='Flights')
                .nlargest(10, 'Flights').assign(Route=lambda x: x['OriginCityName'].str.split(',').str[0] + ' → ' + x['DestCityName'].str.split(',').str[0]),
                x='Flights', y='Route', orientation='h', color='Flights', color_continuous_scale='Blues'
            ).update_layout(template='plotly_white', height=400, showlegend=False, yaxis={'autorange': 'reversed'}))
        ], width=4, style=card_style),
        
        dbc.Col([
            html.H4('Cancellation Reasons', className='text-center'),
            dcc.Graph(figure=px.pie(data, names='CancellationCode', hole=0.4,
                                    color_discrete_sequence=px.colors.qualitative.Set2)
                     .update_layout(template='plotly_white', height=400))
        ], width=4, style=card_style)
    ]),
    
    dbc.Row([
        dbc.Col([
            html.H4('Monthly Flight Trends', className='text-center'),
            dcc.Graph(figure=px.line(
                data.groupby('Month').size().reset_index(name='Flights'),
                x='Month', y='Flights', markers=True, color_discrete_sequence=['#9b59b6']
            ).update_layout(template='plotly_white', height=350))
        ], width=6, style=card_style),
        
        dbc.Col([
            html.H4('State-wise Flight Distribution', className='text-center'),
            dcc.Graph(figure=px.choropleth(
                data.groupby('OriginState').size().reset_index(name='Flights'),
                locations='OriginState', locationmode='USA-states', color='Flights',
                color_continuous_scale='Viridis', scope='usa'
            ).update_layout(template='plotly_white', height=350, geo=dict(bgcolor='rgba(0,0,0,0)')))
        ], width=6, style=card_style)
    ]),
    
    dbc.Row([
        dbc.Col([
            html.H4('Delay Distribution', className='text-center'),
            dcc.Graph(figure=go.Figure(data=[
                go.Violin(name='DepDelay', y=data['DepDelay'].dropna(), box_visible=True, line_color='#3498db', fillcolor='#3498db', opacity=0.6),
                go.Violin(name='ArrDelay', y=data['ArrDelay'].dropna(), box_visible=True, line_color='#e74c3c', fillcolor='#e74c3c', opacity=0.6)
            ]).update_layout(template='plotly_white', height=350, violinmode='group'))
        ], width=12, style=card_style)
    ])
], fluid=True)

@callback(
    Output('carrier-chart', 'figure'),
    [Input('carrier-selector', 'value')]
)
def update_carrier_chart(carriers):
    if not isinstance(carriers, list):
        carriers = [carriers]
    filtered = data[data['Carrier'].isin(carriers)]
    dist_counts = filtered.groupby('DistanceGroup').size().reset_index(name='Flights')
    fig = px.pie(dist_counts, values='Flights', names='DistanceGroup', title='Flights by Distance Group')
    return fig.update_layout(template='plotly_white', height=400)

if __name__ == '__main__':
    app.run(debug=False)
