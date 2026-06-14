import React from 'react';
import { X, Briefcase, ChefHat, Shield, CheckCircle, AlertTriangle, UserCheck, Clock } from 'lucide-react';
import './pages/roster.css';

function CrewSwitchModal({ isOpen, onClose, role, candidates, onAssign, flightRequirements, assignedIds = [] }) {
  if (!isOpen) return null;

  const stringAssignedIds = assignedIds.map(id => String(id));

  const sortedCandidates = candidates.map(person => {
    let isMatch = true;
    let messages = [];

    // Vehicle-type / licence check
    const pLic = person.vehicleRestriction || person.vehicleRestrictions;
    const reqLic = flightRequirements.vehicleType;
    if (Array.isArray(pLic)) {
      if (!pLic.some(l => l.includes(reqLic) || reqLic.includes(l))) isMatch = false;
    } else if (pLic && reqLic) {
      if (!pLic.includes(reqLic) && !reqLic.includes(pLic)) isMatch = false;
    }

    const isAlreadyOnBoard = stringAssignedIds.includes(String(person.id));
    const isInactive       = person.is_active === false;
    const daysLeft         = person.days_until_expiry ?? null;
    const isExpiringSoon   = daysLeft !== null && daysLeft >= 0 && daysLeft < 30;

    if (isMatch) messages.push('License Match');
    else messages.push('License Warning');

    return { ...person, isMatch, messages, isAlreadyOnBoard, isInactive, daysLeft, isExpiringSoon };
  });

  // Active crew first, then inactive
  const ordered = [
    ...sortedCandidates.filter(p => !p.isInactive),
    ...sortedCandidates.filter(p => p.isInactive),
  ];

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div
        className="modal-content"
        onClick={e => e.stopPropagation()}
        style={{ maxWidth: '500px', display: 'flex', flexDirection: 'column', maxHeight: '90vh' }}
      >
        {/* HEADER */}
        <div className="modal-header" style={{ flexShrink: 0 }}>
          <div>
            <h3 style={{ margin: 0 }}>Select {role === 'pilot' ? 'Pilot' : 'Cabin Crew'}</h3>
            <div style={{ fontSize: '0.75rem', color: '#666', marginTop: '4px' }}>
              Required: <strong>{flightRequirements.vehicleType}</strong>
            </div>
          </div>
          <button className="close-btn" onClick={onClose}><X size={20} /></button>
        </div>

        {/* BODY */}
        <div className="modal-body" style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
          <div className="candidate-list" style={{
            display: 'flex',
            flexDirection: 'column',
            gap: '10px',
            maxHeight: '400px',
            overflowY: 'auto',
            paddingRight: '5px',
          }}>
            {ordered.length > 0 ? ordered.map(person => {
              // Card background logic
              let cardBg     = person.isAlreadyOnBoard ? '#f1f5f9' : '#f8fafc';
              let cardBorder = person.isAlreadyOnBoard ? '1px solid #cbd5e1' : '1px solid #e2e8f0';
              let cardOpacity = 1;

              if (person.isInactive) {
                cardBg      = '#fff1f2';   // soft red — licence expired
                cardBorder  = '1px solid #fca5a5';
                cardOpacity = 0.85;
              } else if (person.isExpiringSoon) {
                cardBg     = '#fffbeb';    // soft amber — expiring within 30 days
                cardBorder = '1px solid #fcd34d';
              }

              return (
                <div
                  key={person.id}
                  className="info-value-box"
                  title={
                    person.isInactive
                      ? 'Licence expired — cannot be assigned'
                      : person.isExpiringSoon
                        ? `Licence expires in ${person.daysLeft} day${person.daysLeft === 1 ? '' : 's'}`
                        : undefined
                  }
                  style={{
                    justifyContent: 'space-between',
                    border: cardBorder,
                    backgroundColor: cardBg,
                    opacity: cardOpacity,
                    flexShrink: 0,
                  }}
                >
                  {/* LEFT: avatar icon + info */}
                  <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                    <div style={{ position: 'relative' }}>
                      <div style={{
                        backgroundColor: person.isInactive
                          ? '#fee2e2'
                          : role === 'pilot' ? '#e0f2fe' : '#fff7ed',
                        padding: '12px', borderRadius: '50%',
                        color: person.isInactive
                          ? '#dc2626'
                          : role === 'pilot' ? '#0369a1' : '#c2410c',
                      }}>
                        {person.type === 'Chef' || person.type === 'CHEF'
                          ? <ChefHat size={20} />
                          : <Briefcase size={20} />}
                      </div>
                    </div>

                    <div>
                      <div style={{ fontWeight: '700', color: '#333', display: 'flex', alignItems: 'center', gap: '5px', flexWrap: 'wrap' }}>
                        {person.name}

                        {/* Already assigned badge */}
                        {person.isAlreadyOnBoard && (
                          <span style={{
                            fontSize: '0.7rem', background: '#94a3b8', color: 'white',
                            padding: '2px 6px', borderRadius: '4px',
                            display: 'flex', alignItems: 'center', gap: '3px',
                          }}>
                            <UserCheck size={10} /> Assigned
                          </span>
                        )}

                        {/* Expiring-soon badge (yellow) */}
                        {!person.isInactive && person.isExpiringSoon && (
                          <span style={{
                            fontSize: '0.7rem', background: '#f59e0b', color: 'white',
                            padding: '2px 7px', borderRadius: '4px',
                            display: 'flex', alignItems: 'center', gap: '3px',
                          }}>
                            <Clock size={10} /> {person.daysLeft}d left
                          </span>
                        )}

                        {/* Expired badge (red) */}
                        {person.isInactive && (
                          <span style={{
                            fontSize: '0.7rem', background: '#dc2626', color: 'white',
                            padding: '2px 7px', borderRadius: '4px',
                            display: 'flex', alignItems: 'center', gap: '3px',
                          }}>
                            <AlertTriangle size={10} /> Expired
                          </span>
                        )}
                      </div>

                      <div style={{ fontSize: '0.8rem', color: '#555', marginTop: '2px' }}>
                        {role === 'pilot'
                          ? `${person.seniority || ''} • Range: ${person.allowedRange || 0} km`
                          : `${person.type || ''}`}
                      </div>

                      {!person.isMatch && (
                        <div style={{ fontSize: '0.7rem', color: '#b91c1c', marginTop: '2px', display: 'flex', alignItems: 'center', gap: '3px' }}>
                          <AlertTriangle size={10} /> Wrong License
                        </div>
                      )}
                    </div>
                  </div>

                  {/* ASSIGN BUTTON */}
                  <button
                    onClick={() => onAssign(person)}
                    disabled={person.isAlreadyOnBoard || person.isInactive}
                    className="btn-switch"
                    style={{
                      backgroundColor: person.isInactive
                        ? '#ef4444'
                        : person.isAlreadyOnBoard ? '#94a3b8' : '#0f172a',
                      color: 'white', border: 'none',
                      cursor: (person.isAlreadyOnBoard || person.isInactive) ? 'not-allowed' : 'pointer',
                      padding: '8px 16px', borderRadius: '6px',
                      opacity: person.isInactive ? 0.7 : 1,
                    }}
                  >
                    {person.isInactive ? 'Inactive' : person.isAlreadyOnBoard ? 'Active' : 'Assign'}
                  </button>
                </div>
              );
            }) : (
              <div style={{ padding: '20px', textAlign: 'center', color: '#666' }}>
                No available crew found.
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default CrewSwitchModal;
