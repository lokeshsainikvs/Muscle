/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { useState, useRef, KeyboardEvent } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { 
  Sparkles, 
  Download, 
  Image as ImageIcon, 
  Loader2, 
  AlertCircle, 
  RefreshCw,
  ArrowRight,
  History
} from 'lucide-react';
import { generateImage, GeneratedImage } from './services/geminiService';

export default function App() {
  const [prompt, setPrompt] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [currentImage, setCurrentImage] = useState<GeneratedImage | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [history, setHistory] = useState<GeneratedImage[]>([]);
  const [showHistory, setShowHistory] = useState(false);
  
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const handleGenerate = async () => {
    if (!prompt.trim()) return;

    setIsGenerating(true);
    setError(null);

    try {
      const result = await generateImage(prompt);
      setCurrentImage(result);
      setHistory(prev => [result, ...prev].slice(0, 10)); // Keep last 10
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong');
    } finally {
      setIsGenerating(false);
    }
  };

  const handleDownload = () => {
    if (!currentImage) return;
    const link = document.createElement('a');
    link.href = currentImage.url;
    link.download = `dreamcanvas-${Date.now()}.png`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key === 'Enter' && e.ctrlKey) {
      handleGenerate();
    }
  };

  const selectFromHistory = (img: GeneratedImage) => {
    setCurrentImage(img);
    setPrompt(img.prompt);
    setShowHistory(false);
  };

  return (
    <div className="min-h-screen flex flex-col items-center p-4 md:p-8 max-w-6xl mx-auto">
      {/* Header */}
      <header className="w-full flex justify-between items-center mb-12">
        <div className="flex items-center gap-2">
          <div className="bg-indigo-600 p-2 rounded-xl shadow-lg shadow-indigo-500/20">
            <Sparkles className="w-6 h-6 text-white" />
          </div>
          <h1 className="text-2xl font-display font-bold tracking-tight">DreamCanvas</h1>
        </div>
        
        <button 
          onClick={() => setShowHistory(!showHistory)}
          className="p-2 hover:bg-slate-900 rounded-full transition-colors relative group"
          title="History"
        >
          <History className="w-6 h-6 text-slate-400 group-hover:text-white" />
          {history.length > 0 && (
            <span className="absolute top-0 right-0 w-2 h-2 bg-indigo-500 rounded-full border-2 border-slate-950" />
          )}
        </button>
      </header>

      <main className="w-full grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Input Section */}
        <div className="lg:col-span-5 space-y-6">
          <div className="space-y-4">
            <h2 className="text-3xl md:text-4xl font-display font-bold leading-tight">
              What can you <span className="text-indigo-400">imagine</span>?
            </h2>
            <p className="text-slate-400 text-lg">
              Describe the image you want to create in detail. The more specific, the better the results.
            </p>
          </div>

          <div className="relative group">
            <textarea
              ref={textareaRef}
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="A futuristic city with neon lights, flying cars, and a purple sunset..."
              className="w-full h-48 p-6 bg-slate-900 border border-slate-800 rounded-2xl focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none transition-all resize-none text-lg placeholder:text-slate-600"
            />
            <div className="absolute bottom-4 right-4 text-xs text-slate-500 pointer-events-none">
              Ctrl + Enter to generate
            </div>
          </div>

          <button
            onClick={handleGenerate}
            disabled={isGenerating || !prompt.trim()}
            className={`w-full py-4 px-6 rounded-2xl font-bold text-lg flex items-center justify-center gap-2 transition-all shadow-xl
              ${isGenerating || !prompt.trim() 
                ? 'bg-slate-800 text-slate-500 cursor-not-allowed' 
                : 'bg-indigo-600 hover:bg-indigo-500 text-white shadow-indigo-500/20 active:scale-[0.98]'
              }`}
          >
            {isGenerating ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                Generating Magic...
              </>
            ) : (
              <>
                <Sparkles className="w-5 h-5" />
                Generate Image
              </>
            )}
          </button>

          {error && (
            <motion.div 
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="p-4 bg-red-500/10 border border-red-500/20 rounded-xl flex items-start gap-3 text-red-400"
            >
              <AlertCircle className="w-5 h-5 shrink-0 mt-0.5" />
              <p className="text-sm">{error}</p>
            </motion.div>
          )}

          {/* Tips */}
          <div className="pt-4 border-t border-slate-900">
            <h3 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-3">Quick Tips</h3>
            <ul className="space-y-2 text-sm text-slate-400">
              <li className="flex items-center gap-2">
                <ArrowRight className="w-3 h-3 text-indigo-500" />
                Include lighting (e.g., "golden hour", "cinematic")
              </li>
              <li className="flex items-center gap-2">
                <ArrowRight className="w-3 h-3 text-indigo-500" />
                Specify style (e.g., "oil painting", "3D render", "sketch")
              </li>
              <li className="flex items-center gap-2">
                <ArrowRight className="w-3 h-3 text-indigo-500" />
                Mention camera angles (e.g., "wide shot", "macro")
              </li>
            </ul>
          </div>
        </div>

        {/* Display Section */}
        <div className="lg:col-span-7 flex flex-col items-center justify-center min-h-[400px] lg:min-h-[600px] relative">
          <AnimatePresence mode="wait">
            {isGenerating ? (
              <motion.div
                key="loading"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 1.1 }}
                className="w-full aspect-square max-w-[600px] bg-slate-900 rounded-3xl border border-slate-800 flex flex-col items-center justify-center gap-6 p-12 text-center"
              >
                <div className="relative">
                  <div className="w-24 h-24 border-4 border-indigo-500/20 border-t-indigo-500 rounded-full animate-spin" />
                  <Sparkles className="w-8 h-8 text-indigo-400 absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 animate-pulse" />
                </div>
                <div className="space-y-2">
                  <h3 className="text-xl font-bold">Dreaming up your image...</h3>
                  <p className="text-slate-400">This usually takes about 10-15 seconds.</p>
                </div>
              </motion.div>
            ) : currentImage ? (
              <motion.div
                key="result"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="w-full max-w-[600px] space-y-4"
              >
                <div className="relative group rounded-3xl overflow-hidden shadow-2xl shadow-black/50 border border-slate-800">
                  <img 
                    src={currentImage.url} 
                    alt={currentImage.prompt}
                    className="w-full aspect-square object-cover"
                    referrerPolicy="no-referrer"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity flex items-end p-6">
                    <button 
                      onClick={handleDownload}
                      className="bg-white text-black px-4 py-2 rounded-full font-bold flex items-center gap-2 hover:bg-slate-200 transition-colors"
                    >
                      <Download className="w-4 h-4" />
                      Download
                    </button>
                  </div>
                </div>
                <div className="flex justify-between items-center px-2">
                  <p className="text-sm text-slate-400 italic line-clamp-1 flex-1 mr-4">
                    "{currentImage.prompt}"
                  </p>
                  <button 
                    onClick={handleGenerate}
                    className="p-2 bg-slate-900 hover:bg-slate-800 rounded-lg transition-colors text-slate-400 hover:text-white"
                    title="Regenerate"
                  >
                    <RefreshCw className="w-5 h-5" />
                  </button>
                </div>
              </motion.div>
            ) : (
              <motion.div
                key="empty"
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="w-full aspect-square max-w-[600px] bg-slate-900/50 border-2 border-dashed border-slate-800 rounded-3xl flex flex-col items-center justify-center text-slate-500 p-12 text-center"
              >
                <div className="bg-slate-900 p-6 rounded-full mb-6">
                  <ImageIcon className="w-12 h-12" />
                </div>
                <h3 className="text-xl font-bold text-slate-300 mb-2">Your masterpiece awaits</h3>
                <p className="max-w-xs">Enter a prompt on the left to start generating unique AI art.</p>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </main>

      {/* History Sidebar/Overlay */}
      <AnimatePresence>
        {showHistory && (
          <>
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setShowHistory(false)}
              className="fixed inset-0 bg-black/60 backdrop-blur-sm z-40"
            />
            <motion.div 
              initial={{ x: '100%' }}
              animate={{ x: 0 }}
              exit={{ x: '100%' }}
              transition={{ type: 'spring', damping: 25, stiffness: 200 }}
              className="fixed top-0 right-0 h-full w-full max-w-md bg-slate-950 border-l border-slate-800 z-50 p-6 flex flex-col shadow-2xl"
            >
              <div className="flex justify-between items-center mb-8">
                <h2 className="text-xl font-display font-bold">Recent Generations</h2>
                <button 
                  onClick={() => setShowHistory(false)}
                  className="p-2 hover:bg-slate-900 rounded-full transition-colors"
                >
                  <RefreshCw className="w-5 h-5 rotate-45" />
                </button>
              </div>

              {history.length === 0 ? (
                <div className="flex-1 flex flex-col items-center justify-center text-slate-500 text-center p-8">
                  <History className="w-12 h-12 mb-4 opacity-20" />
                  <p>No history yet. Start generating to see your creations here!</p>
                </div>
              ) : (
                <div className="flex-1 overflow-y-auto pr-2 space-y-6">
                  {history.map((img, idx) => (
                    <motion.div 
                      key={idx}
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: idx * 0.05 }}
                      onClick={() => selectFromHistory(img)}
                      className="group cursor-pointer space-y-2"
                    >
                      <div className="relative aspect-square rounded-2xl overflow-hidden border border-slate-800 group-hover:border-indigo-500 transition-colors">
                        <img 
                          src={img.url} 
                          alt={img.prompt}
                          className="w-full h-full object-cover"
                          referrerPolicy="no-referrer"
                        />
                        <div className="absolute inset-0 bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                          <span className="bg-white text-black px-4 py-2 rounded-full text-sm font-bold">View</span>
                        </div>
                      </div>
                      <p className="text-xs text-slate-500 line-clamp-2 group-hover:text-slate-300 transition-colors">
                        {img.prompt}
                      </p>
                    </motion.div>
                  ))}
                </div>
              )}
            </motion.div>
          </>
        )}
      </AnimatePresence>

      <footer className="mt-auto pt-12 pb-4 text-slate-600 text-sm">
        Powered by Google Gemini AI • Built with React & Tailwind
      </footer>
    </div>
  );
}
