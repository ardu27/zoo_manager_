import React, { useState, useEffect, useContext } from 'react';
import { getStatsByCategory, getStatsByDiet, getStatsByHabitat, exportWordReport } from '../controllers/ReportingController';
import { BarChart, Bar, PieChart, Pie, XAxis, YAxis, Tooltip, Cell, ResponsiveContainer } from 'recharts';
import EmployeeDashboard from './EmployeeDashboard';
import { LanguageContext } from '../context/LanguageContext';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#A28CFE'];

const ManagerDashboard = () => {
    const { t } = useContext(LanguageContext);
    const [stats, setStats] = useState({ categories: [], diets: [], habitats: [] });

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const [categories, diets, habitats] = await Promise.all([
                    getStatsByCategory(),
                    getStatsByDiet(),
                    getStatsByHabitat()
                ]);
                
                const formatData = (data, keyName, valName) => data.map(item => ({ name: item[keyName], value: item[valName] }));
                
                setStats({
                    categories: formatData(categories, 'category', 'count'),
                    diets: formatData(diets, 'diet_type', 'count'),
                    habitats: formatData(habitats, 'habitat', 'count')
                });
            } catch (err) {
                console.error("Failed to fetch stats", err);
            }
        };
        fetchStats();
    }, []);

    const exportWord = async () => {
        try {
            const blobData = await exportWordReport();
            const blob = new Blob([blobData]);
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'manager_report.docx';
            a.click();
        } catch (err) {
            alert('Word Export failed');
        }
    };

    return (
        <div className="dashboard">
            <h1>{t('manager_dashboard')}</h1>
            <button onClick={exportWord} className="btn-primary">{t('export_word')}</button>
            
            <div className="charts-grid" style={{ display: 'flex', flexWrap: 'wrap', gap: '20px', marginTop: '20px' }}>
                <div style={{ width: '400px', height: '300px' }}>
                    <h3>{t('animals_per_category')}</h3>
                    <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={stats.categories}>
                            <XAxis dataKey="name" />
                            <YAxis />
                            <Tooltip />
                            <Bar dataKey="value" fill="#8884d8" />
                        </BarChart>
                    </ResponsiveContainer>
                </div>

                <div style={{ width: '400px', height: '300px' }}>
                    <h3>{t('diet_distribution')}</h3>
                    <ResponsiveContainer width="100%" height="100%">
                        <PieChart>
                            <Pie data={stats.diets} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={80} fill="#82ca9d" label>
                                {stats.diets.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                ))}
                            </Pie>
                            <Tooltip />
                        </PieChart>
                    </ResponsiveContainer>
                </div>

                <div style={{ width: '400px', height: '300px' }}>
                    <h3>{t('top_habitats')}</h3>
                    <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={stats.habitats} layout="vertical">
                            <XAxis type="number" />
                            <YAxis dataKey="name" type="category" width={80} />
                            <Tooltip />
                            <Bar dataKey="value" fill="#ffc658" />
                        </BarChart>
                    </ResponsiveContainer>
                </div>
            </div>
            
            <hr />
            <EmployeeDashboard />
        </div>
    );
};

export default ManagerDashboard;
