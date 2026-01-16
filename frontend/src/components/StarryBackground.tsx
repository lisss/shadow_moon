import React, { useEffect, useRef } from 'react';
import '../styles/StarryBackground.css';

const StarryBackground: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    // Set canvas size
    const resizeCanvas = () => {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      drawStars();
    };

    const drawStars = () => {
      ctx.fillStyle = '#0a0a1a';
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      // Generate stars with consistent seed
      const starCount = 200;
      const stars: { x: number; y: number; size: number; opacity: number }[] = [];
      
      // Use a seeded random for consistent star positions
      let seed = 42;
      const seededRandom = () => {
        seed = (seed * 9301 + 49297) % 233280;
        return seed / 233280;
      };

      for (let i = 0; i < starCount; i++) {
        stars.push({
          x: seededRandom() * canvas.width,
          y: seededRandom() * canvas.height,
          size: seededRandom() * 2 + 0.5,
          opacity: seededRandom() * 0.5 + 0.5,
        });
      }

      // Draw stars
      stars.forEach(star => {
        ctx.beginPath();
        ctx.arc(star.x, star.y, star.size, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(255, 255, 255, ${star.opacity})`;
        ctx.fill();
      });

      // Add some twinkling stars
      const animateStars = () => {
        // Add subtle animation here if desired
      };

      animateStars();
    };

    resizeCanvas();
    window.addEventListener('resize', resizeCanvas);

    return () => {
      window.removeEventListener('resize', resizeCanvas);
    };
  }, []);

  return <canvas ref={canvasRef} className="starry-background" />;
};

export default StarryBackground;
