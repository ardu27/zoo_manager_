import React from 'react';
import { BarChart, Bar, PieChart, Pie, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

const COLORS = ['#1a3c2e', '#c8a84b', '#f44336', '#4caf50', '#2196f3'];

const StatChart = ({ type, data, title }) => {
    return (
        <div className="stat-chart">
            <h3>{title}</h3>
            <ResponsiveContainer width="100%" height={300}>
                {type === 'bar' && (
                    <BarChart data={data}>
                        <XAxis dataKey="name" />
                        <YAxis />
                        <Tooltip />
                        <Legend />
                        <Bar dataKey="value" fill="#c8a84b" />
                    </BarChart>
                )}
                {type === 'horizontal-bar' && (
                    <BarChart data={data} layout="vertical">
                        <XAxis type="number" />
                        <YAxis dataKey="name" type="category" width={100} />
                        <Tooltip />
                        <Legend />
                        <Bar dataKey="value" fill="#1a3c2e" />
                    </BarChart>
                )}
                {type === 'pie' && (
                    <PieChart>
                        <Pie data={data} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100} label>
                            {data.map((entry, index) => (
                                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                            ))}
                        </Pie>
                        <Tooltip />
                        <Legend />
                    </PieChart>
                )}
            </ResponsiveContainer>
        </div>
    );
};

export default StatChart;
