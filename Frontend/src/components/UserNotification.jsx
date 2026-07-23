import React, { useState, useEffect, useContext } from 'react';
import { AuthContext } from '../context/AuthContext';
import { getNotifications, markNotificationRead } from '../controllers/NotificationController';

const UserNotification = () => {
    const { user } = useContext(AuthContext);
    const [notifications, setNotifications] = useState([]);

    useEffect(() => {
        if (!user) {
            setNotifications([]);
            return;
        }
        
        const loadNotifications = async () => {
            try {
                const data = await getNotifications(user.id);
                setNotifications(data);
            } catch (err) {
                console.error("Failed to fetch notifications");
            }
        };

        loadNotifications();
        
        const interval = setInterval(loadNotifications, 30000); // Polling la 30 secunde
        return () => clearInterval(interval);
    }, [user]);

    const dismissCurrent = async () => {
        if (notifications.length === 0) return;
        const currentId = notifications[0].id;
        
        try {
            await markNotificationRead(currentId);
            setNotifications(notifications.slice(1));
        } catch (err) {
            console.error("Failed to dismiss notification");
        }
    };

    if (!user || notifications.length === 0) return null;

    const currentNotification = notifications[0];

    return (
        <div style={{
            position: 'fixed',
            top: '80px',
            right: '20px',
            backgroundColor: currentNotification.type === 'email' ? '#3498db' : '#e67e22',
            color: '#fff',
            padding: '1rem',
            borderRadius: '8px',
            boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
            zIndex: 9999,
            display: 'flex',
            alignItems: 'center',
            gap: '1rem',
            maxWidth: '350px'
        }}>
            <div>
                <strong>New Notification ({notifications.length} pending)</strong>
                <p style={{ margin: '0.5rem 0 0 0', fontSize: '0.9rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    {currentNotification.type === 'sms' ? '📱 Ai un SMS nou:' : '✉️ Ai un email nou:'} {currentNotification.message}
                </p>
            </div>
            <button 
                onClick={dismissCurrent}
                style={{
                    background: 'none',
                    border: 'none',
                    color: '#fff',
                    fontSize: '1.2rem',
                    fontWeight: 'bold',
                    cursor: 'pointer',
                    alignSelf: 'flex-start'
                }}
            >
                &times;
            </button>
        </div>
    );
};

export default UserNotification;
