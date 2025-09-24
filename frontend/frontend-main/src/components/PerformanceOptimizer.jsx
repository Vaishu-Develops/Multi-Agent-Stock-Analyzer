import { useEffect } from 'react';

const PerformanceOptimizer = () => {
  useEffect(() => {
    // Preload critical resources
    const preloadResources = () => {
      // Preload fonts
      const fontLink = document.createElement('link');
      fontLink.rel = 'preload';
      fontLink.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap';
      fontLink.as = 'style';
      fontLink.onload = function() { this.rel = 'stylesheet'; };
      document.head.appendChild(fontLink);

      // Preload critical API endpoints
      // Service worker temporarily disabled due to caching issues
      // if ('serviceWorker' in navigator) {
      //   navigator.serviceWorker.register('/sw.js').catch(() => {
      //     // Service worker registration failed, continue without it
      //   });
      // }
    };

    // Optimize images with lazy loading
    const optimizeImages = () => {
      const images = document.querySelectorAll('img[data-src]');
      const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
            imageObserver.unobserve(img);
          }
        });
      });

      images.forEach(img => imageObserver.observe(img));
    };

    // Add critical CSS inline to prevent layout shifts
    const addCriticalCSS = () => {
      const criticalCSS = `
        .glass-panel {
          backdrop-filter: blur(10px);
          background: rgba(17, 24, 39, 0.8);
          border: 1px solid rgba(75, 85, 99, 0.3);
        }
        .bg-deep-space {
          background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        }
        /* Prevent layout shifts */
        .stock-input-container {
          min-height: 120px;
        }
        .analysis-results {
          min-height: 800px;
        }
        .key-metrics-grid {
          min-height: 300px;
        }
        .glass-panel {
          min-height: 200px;
        }
        /* Reserve space for components */
        .executive-summary {
          min-height: 250px;
        }
        .risk-assessment {
          min-height: 200px;
        }
        .future-outlook {
          min-height: 200px;
        }
        /* Prevent font loading shifts */
        body {
          font-display: swap;
        }
        /* Skeleton loading styles */
        .skeleton {
          background: linear-gradient(90deg, #374151 25%, #4b5563 50%, #374151 75%);
          background-size: 200% 100%;
          animation: loading 1.5s infinite;
        }
        @keyframes loading {
          0% { background-position: 200% 0; }
          100% { background-position: -200% 0; }
        }
      `;

      const style = document.createElement('style');
      style.textContent = criticalCSS;
      document.head.appendChild(style);
    };

    // Performance monitoring
    const monitorPerformance = () => {
      if ('performance' in window) {
        // Monitor Core Web Vitals
        const observer = new PerformanceObserver((list) => {
          list.getEntries().forEach((entry) => {
            if (entry.entryType === 'largest-contentful-paint') {
              console.log('LCP:', entry.startTime);
            }
            if (entry.entryType === 'first-input') {
              console.log('FID:', entry.processingStart - entry.startTime);
            }
            if (entry.entryType === 'layout-shift') {
              if (!entry.hadRecentInput) {
                console.log('CLS:', entry.value);
              }
            }
          });
        });

        observer.observe({ entryTypes: ['largest-contentful-paint', 'first-input', 'layout-shift'] });
      }
    };

    // Initialize optimizations
    preloadResources();
    optimizeImages();
    addCriticalCSS();
    monitorPerformance();

    // Cleanup
    return () => {
      // Cleanup observers if needed
    };
  }, []);

  return null; // This component doesn't render anything
};

export default PerformanceOptimizer;
