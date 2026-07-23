import React, { useState, useContext, useEffect } from 'react';
import { getAllUsers, exportUsers, updateUser, registerUser, deleteUser } from '../controllers/UserController';
import { sendNotification } from '../controllers/NotificationController';
import { LanguageContext } from '../context/LanguageContext';
import ManagerDashboard from './ManagerDashboard';
import Modal from '../components/Modal';

import { AuthContext } from '../context/AuthContext';

const AdminDashboard = () => {
    const { t } = useContext(LanguageContext);
    const { user: currentUser } = useContext(AuthContext);
    const [users, setUsers] = useState([]);
    const [filterRole, setFilterRole] = useState('');
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [form, setForm] = useState({ id: '', username: '', password: '', email: '', phone: '', role: 'employee' });

    useEffect(() => {
        fetchUsers();
    }, [filterRole]);

    const fetchUsers = async () => {
        try {
            const data = await getAllUsers(filterRole);
            setUsers(data);
        } catch (err) { console.error(err); }
    };

    const handleExportUsers = async () => {
        try {
            const blobData = await exportUsers('csv');
            const blob = new Blob([blobData], { type: 'text/csv' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'users.csv';
            a.click();
        } catch (err) { alert('Export users failed'); }
    };

    const [customNotify, setCustomNotify] = useState({ receiver_id: '', type: 'email', message: '' });

    const handleSendCustomNotification = async (e) => {
        e.preventDefault();
        if (!customNotify.receiver_id || !customNotify.message) {
            alert("Te rog selectează un user și scrie un mesaj!");
            return;
        }
        try {
            await sendNotification({
                sender_id: currentUser.id,
                receiver_id: parseInt(customNotify.receiver_id),
                message: customNotify.message,
                type: customNotify.type
            });
            alert("Notificare trimisă cu succes!");
            setCustomNotify({ ...customNotify, message: '' });
        } catch (err) {
            alert("Eroare la trimiterea notificării");
        }
    };

    const handleSave = async (e) => {
        e.preventDefault();
        try {
            if (form.id) {
                await updateUser(form.id, form);
            } else {
                await registerUser(form);
            }
            setIsModalOpen(false);
            fetchUsers();
        } catch (err) { alert('Save failed'); }
    };

    const handleDelete = async (u) => {
        if (!window.confirm('Are you sure?')) return;
        try {
            await deleteUser(u.id);
            fetchUsers();
        } catch (err) { alert('Delete failed'); }
    };

    const openEdit = (u) => { setForm({...u, phone: u.phone || ''}); setIsModalOpen(true); };
    const openAdd = () => { setForm({ id: '', username: '', password: '', email: '', phone: '', role: 'employee' }); setIsModalOpen(true); };

    return (
        <div className="dashboard">
            <h1>{t('admin_dashboard')}</h1>
            
            <section style={{ background: '#f8f9fa', padding: '1rem', borderRadius: '8px', marginBottom: '2rem', border: '1px solid #ddd' }}>
                <h3>Trimite Notificare Custom</h3>
                <form onSubmit={handleSendCustomNotification} style={{ display: 'flex', flexDirection: 'column', gap: '1rem', maxWidth: '500px' }}>
                    <select value={customNotify.receiver_id} onChange={e => setCustomNotify({...customNotify, receiver_id: e.target.value})} required style={{ padding: '0.5rem' }}>
                        <option value="">-- Selectează Destinatar --</option>
                        {users.map(u => (
                            <option key={u.id} value={u.id}>{u.username} ({u.role})</option>
                        ))}
                    </select>
                    
                    <div style={{ display: 'flex', gap: '1rem' }}>
                        <label>
                            <input type="radio" name="notifyType" value="email" checked={customNotify.type === 'email'} onChange={e => setCustomNotify({...customNotify, type: e.target.value})} /> Email
                        </label>
                        <label>
                            <input type="radio" name="notifyType" value="sms" checked={customNotify.type === 'sms'} onChange={e => setCustomNotify({...customNotify, type: e.target.value})} /> SMS
                        </label>
                    </div>

                    <textarea 
                        value={customNotify.message} 
                        onChange={e => setCustomNotify({...customNotify, message: e.target.value})} 
                        placeholder="Scrie mesajul aici..."
                        required
                        rows="3"
                        style={{ padding: '0.5rem', fontFamily: 'inherit' }}
                    />
                    
                    <button type="submit" className="btn-primary" style={{ alignSelf: 'flex-start' }}>Trimite Notificare</button>
                </form>
            </section>

            <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem', flexWrap: 'wrap' }}>
                <button onClick={openAdd} className="btn-primary">{t('add_user')}</button>
                <button onClick={handleExportUsers} className="btn-primary">Export CSV</button>
                <select value={filterRole} onChange={(e) => setFilterRole(e.target.value)} style={{padding: '0.5rem', borderRadius: '4px'}}>
                    <option value="">{t('all')} {t('role')}s</option>
                    <option value="admin">Admin</option>
                    <option value="manager">Manager</option>
                    <option value="employee">Employee</option>
                </select>
            </div>

            <table className="users-table">
                <thead>
                    <tr><th>ID</th><th>{t('username')}</th><th>Email</th><th>{t('phone')}</th><th>{t('role')}</th><th>{t('actions')}</th></tr>
                </thead>
                <tbody>
                    {users.map(u => (
                        <tr key={u.id}>
                            <td>{u.id}</td><td>{u.username}</td><td>{u.email}</td><td>{u.phone || 'N/A'}</td><td>{u.role}</td>
                            <td>
                                <button onClick={() => openEdit(u)} className="btn-primary" style={{marginRight: '0.5rem'}}>{t('edit')}</button>
                                <button onClick={() => handleDelete(u)} className="btn-primary" style={{background: 'darkred', color: 'white'}}>{t('delete')}</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>

            <Modal isOpen={isModalOpen} onClose={() => setIsModalOpen(false)} title={form.id ? t('edit_user') : t('add_user')}>
                <form onSubmit={handleSave} className="crud-form">
                    <input required placeholder={t('username')} value={form.username} onChange={e => setForm({...form, username: e.target.value})} />
                    <input required type="email" placeholder="Email" value={form.email} onChange={e => setForm({...form, email: e.target.value})} />
                    <input type="text" placeholder={t('phone')} value={form.phone} onChange={e => setForm({...form, phone: e.target.value})} />
                    {!form.id && <input required type="password" placeholder={t('password')} value={form.password} onChange={e => setForm({...form, password: e.target.value})} />}
                    <select value={form.role} onChange={e => setForm({...form, role: e.target.value})}>
                        <option value="employee">Employee</option>
                        <option value="manager">Manager</option>
                        <option value="admin">Admin</option>
                    </select>
                    <button type="submit" className="btn-primary">{t('save')}</button>
                </form>
            </Modal>
            
            <hr />
            <ManagerDashboard />
        </div>
    );
};

export default AdminDashboard;
