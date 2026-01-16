import React, { useEffect, useRef } from 'react';
import '../styles/MoonVisualization.css';

interface MoonVisualizationProps {
  illumination: number;
  phaseAngle: number;
  phaseName: string;
}

const MoonVisualization: React.FC<MoonVisualizationProps> = ({
  illumination,
  phaseAngle,
  phaseName,
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;
    const centerX = width / 2;
    const centerY = height / 2;
    const radius = 120;

    // Clear canvas
    ctx.clearRect(0, 0, width, height);

    // Draw moon base (light gray circle)
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
    ctx.fillStyle = '#f4f4f4';
    ctx.fill();

    // Add subtle craters
    const craters = [
      { x: -30, y: -40, r: 15 },
      { x: 40, y: -20, r: 10 },
      { x: -50, y: 20, r: 12 },
      { x: 20, y: 40, r: 8 },
      { x: -10, y: -10, r: 7 },
      { x: 50, y: 30, r: 9 },
    ];

    craters.forEach(crater => {
      ctx.beginPath();
      ctx.arc(centerX + crater.x, centerY + crater.y, crater.r, 0, Math.PI * 2);
      ctx.fillStyle = '#e0e0e0';
      ctx.fill();
    });

    // Draw shadow based on phase
    if (illumination < 99) {
      ctx.save();
      
      // Create clipping region for the moon
      ctx.beginPath();
      ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
      ctx.clip();

      const shadowOffset = radius * 2 * (1 - illumination / 100);
      
      if (phaseAngle < 180) {
        // Waxing - shadow on left
        ctx.beginPath();
        ctx.ellipse(
          centerX - shadowOffset,
          centerY,
          radius,
          radius,
          0,
          0,
          Math.PI * 2
        );
        ctx.fillStyle = 'rgba(10, 10, 26, 0.85)';
        ctx.fill();
      } else {
        // Waning - shadow on right
        ctx.beginPath();
        ctx.ellipse(
          centerX + shadowOffset,
          centerY,
          radius,
          radius,
          0,
          0,
          Math.PI * 2
        );
        ctx.fillStyle = 'rgba(10, 10, 26, 0.85)';
        ctx.fill();
      }

      ctx.restore();
    }

    // Add glow effect
    ctx.save();
    ctx.globalCompositeOperation = 'destination-over';
    const gradient = ctx.createRadialGradient(
      centerX,
      centerY,
      radius,
      centerX,
      centerY,
      radius + 30
    );
    gradient.addColorStop(0, 'rgba(255, 255, 200, 0.3)');
    gradient.addColorStop(1, 'rgba(255, 255, 200, 0)');
    ctx.fillStyle = gradient;
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius + 30, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }, [illumination, phaseAngle]);

  return (
    <div className="moon-visualization-container">
      <canvas
        ref={canvasRef}
        width={400}
        height={400}
        className="moon-canvas"
      />
      <div className="phase-label">{phaseName}</div>
    </div>
  );
};

export default MoonVisualization;
