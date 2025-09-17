import { useState } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Upload, FileText, Brain, HelpCircle, Zap, CheckCircle, X } from 'lucide-react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [isProcessing, setIsProcessing] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)
  const [dragActive, setDragActive] = useState(false)
  const [selectedAnswers, setSelectedAnswers] = useState({})
  const [showAnswers, setShowAnswers] = useState(false)
  const [flippedCards, setFlippedCards] = useState({})

  const handleDrag = (e) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true)
    } else if (e.type === "dragleave") {
      setDragActive(false)
    }
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const droppedFile = e.dataTransfer.files[0]
      if (validateFile(droppedFile)) {
        setFile(droppedFile)
        setError(null)
      }
    }
  }

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const selectedFile = e.target.files[0]
      if (validateFile(selectedFile)) {
        setFile(selectedFile)
        setError(null)
      }
    }
  }

  const validateFile = (file) => {
    const allowedTypes = ['application/pdf', 'application/vnd.ms-powerpoint', 'application/vnd.openxmlformats-officedocument.presentationml.presentation']
    const maxSize = 50 * 1024 * 1024 // 50MB

    if (!allowedTypes.includes(file.type)) {
      setError('Tipo de arquivo não suportado. Use PDF ou PPT/PPTX.')
      return false
    }

    if (file.size > maxSize) {
      setError('Arquivo muito grande. Máximo 50MB.')
      return false
    }

    return true
  }

  const processDocument = async () => {
    if (!file) return

    setIsProcessing(true)
    setError(null)
    setResults(null)

    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await fetch('/api/upload', {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (response.ok) {
        setResults(data.content)
        setSelectedAnswers({})
        setShowAnswers(false)
        setFlippedCards({})
      } else {
        setError(data.error || 'Erro ao processar documento')
      }
    } catch (err) {
      setError('Erro de conexão. Tente novamente.')
    } finally {
      setIsProcessing(false)
    }
  }

  const handleAnswerSelect = (questionIndex, answer) => {
    setSelectedAnswers(prev => ({
      ...prev,
      [questionIndex]: answer
    }))
  }

  const toggleCardFlip = (index) => {
    setFlippedCards(prev => ({
      ...prev,
      [index]: !prev[index]
    }))
  }

  const resetApp = () => {
    setFile(null)
    setResults(null)
    setError(null)
    setSelectedAnswers({})
    setShowAnswers(false)
    setFlippedCards({})
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-blue-600 p-2 rounded-lg">
                <Brain className="h-6 w-6 text-white" />
              </div>
              <h1 className="text-2xl font-bold text-gray-900">Duplo Clique</h1>
            </div>
            <Badge variant="secondary" className="text-sm">
              Gerador de Resumos e Questões
            </Badge>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {!results ? (
          /* Upload Section */
          <div className="max-w-2xl mx-auto">
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-4">
                Transforme seus documentos em conteúdo educacional
              </h2>
              <p className="text-lg text-gray-600">
                Faça upload de um PDF ou PowerPoint e receba resumos, questões e flashcards automaticamente
              </p>
            </div>

            <Card className="mb-6">
              <CardContent className="p-6">
                <div
                  className={`border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
                    dragActive 
                      ? 'border-blue-500 bg-blue-50' 
                      : 'border-gray-300 hover:border-gray-400'
                  }`}
                  onDragEnter={handleDrag}
                  onDragLeave={handleDrag}
                  onDragOver={handleDrag}
                  onDrop={handleDrop}
                >
                  <Upload className="mx-auto h-12 w-12 text-gray-400 mb-4" />
                  <div className="space-y-2">
                    <p className="text-lg font-medium text-gray-900">
                      Arraste e solte seu arquivo aqui
                    </p>
                    <p className="text-gray-500">ou</p>
                    <label htmlFor="file-upload" className="cursor-pointer">
                      <Button variant="outline" className="mt-2">
                        Selecionar arquivo
                      </Button>
                      <input
                        id="file-upload"
                        type="file"
                        className="hidden"
                        accept=".pdf,.ppt,.pptx"
                        onChange={handleFileChange}
                      />
                    </label>
                  </div>
                  <p className="text-sm text-gray-500 mt-4">
                    Suporte para PDF, PPT e PPTX (máx. 50MB)
                  </p>
                </div>

                {file && (
                  <div className="mt-4 p-4 bg-green-50 border border-green-200 rounded-lg">
                    <div className="flex items-center space-x-3">
                      <FileText className="h-5 w-5 text-green-600" />
                      <span className="text-green-800 font-medium">{file.name}</span>
                      <Button
                        variant="ghost"
                        size="sm"
                        onClick={() => setFile(null)}
                        className="ml-auto text-green-600 hover:text-green-800"
                      >
                        <X className="h-4 w-4" />
                      </Button>
                    </div>
                  </div>
                )}

                {error && (
                  <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
                    <p className="text-red-800">{error}</p>
                  </div>
                )}

                <Button
                  onClick={processDocument}
                  disabled={!file || isProcessing}
                  className="w-full mt-6"
                  size="lg"
                >
                  {isProcessing ? (
                    <>
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                      Processando documento...
                    </>
                  ) : (
                    <>
                      <Zap className="h-4 w-4 mr-2" />
                      Processar Documento
                    </>
                  )}
                </Button>
              </CardContent>
            </Card>

            {/* Features */}
            <div className="grid md:grid-cols-3 gap-6">
              <Card>
                <CardHeader className="text-center">
                  <FileText className="h-8 w-8 text-blue-600 mx-auto mb-2" />
                  <CardTitle className="text-lg">Resumos Inteligentes</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-600 text-center">
                    Pontos-chave extraídos automaticamente do seu documento
                  </p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="text-center">
                  <HelpCircle className="h-8 w-8 text-green-600 mx-auto mb-2" />
                  <CardTitle className="text-lg">Questões Múltipla Escolha</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-600 text-center">
                    10 questões com 5 alternativas cada para testar conhecimento
                  </p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="text-center">
                  <Brain className="h-8 w-8 text-purple-600 mx-auto mb-2" />
                  <CardTitle className="text-lg">Flashcards</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-600 text-center">
                    10 flashcards interativos para memorização eficiente
                  </p>
                </CardContent>
              </Card>
            </div>
          </div>
        ) : (
          /* Results Section */
          <div className="space-y-8">
            <div className="flex items-center justify-between">
              <h2 className="text-2xl font-bold text-gray-900">Resultados do Processamento</h2>
              <Button onClick={resetApp} variant="outline">
                Processar Novo Documento
              </Button>
            </div>

            {/* Resumo */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center space-x-2">
                  <FileText className="h-5 w-5 text-blue-600" />
                  <span>Resumo do Documento</span>
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-2">Resumo Geral:</h4>
                    <p className="text-gray-700 leading-relaxed">{results.resumo.resumo_geral}</p>
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-3">Pontos-Chave:</h4>
                    <div className="grid gap-2">
                      {results.resumo.pontos_chave.map((ponto, index) => (
                        <div key={index} className="flex items-start space-x-2">
                          <CheckCircle className="h-4 w-4 text-green-600 mt-0.5 flex-shrink-0" />
                          <span className="text-gray-700">{ponto}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Questões */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <HelpCircle className="h-5 w-5 text-green-600" />
                    <span>Questões de Múltipla Escolha</span>
                  </div>
                  <Button
                    onClick={() => setShowAnswers(!showAnswers)}
                    variant="outline"
                    size="sm"
                  >
                    {showAnswers ? 'Ocultar' : 'Mostrar'} Respostas
                  </Button>
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-6">
                  {results.questoes.map((questao, index) => (
                    <div key={index} className="border rounded-lg p-4">
                      <h4 className="font-semibold text-gray-900 mb-3">
                        {index + 1}. {questao.pergunta}
                      </h4>
                      <div className="space-y-2">
                        {Object.entries(questao.alternativas).map(([letra, opcao]) => (
                          <label
                            key={letra}
                            className={`flex items-center space-x-3 p-2 rounded cursor-pointer transition-colors ${
                              selectedAnswers[index] === letra
                                ? 'bg-blue-50 border border-blue-200'
                                : 'hover:bg-gray-50'
                            } ${
                              showAnswers && questao.resposta_correta === letra
                                ? 'bg-green-50 border border-green-200'
                                : ''
                            } ${
                              showAnswers && selectedAnswers[index] === letra && questao.resposta_correta !== letra
                                ? 'bg-red-50 border border-red-200'
                                : ''
                            }`}
                          >
                            <input
                              type="radio"
                              name={`question-${index}`}
                              value={letra}
                              checked={selectedAnswers[index] === letra}
                              onChange={() => handleAnswerSelect(index, letra)}
                              className="text-blue-600"
                            />
                            <span className="font-medium text-gray-700">{letra})</span>
                            <span className="text-gray-700">{opcao}</span>
                            {showAnswers && questao.resposta_correta === letra && (
                              <CheckCircle className="h-4 w-4 text-green-600 ml-auto" />
                            )}
                          </label>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Flashcards */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center space-x-2">
                  <Brain className="h-5 w-5 text-purple-600" />
                  <span>Flashcards</span>
                </CardTitle>
                <CardDescription>
                  Clique nos cards para ver as respostas
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {results.flashcards.map((card, index) => (
                    <div
                      key={index}
                      className="relative h-32 cursor-pointer"
                      onClick={() => toggleCardFlip(index)}
                    >
                      <div className={`absolute inset-0 w-full h-full transition-transform duration-500 transform-style-preserve-3d ${
                        flippedCards[index] ? 'rotate-y-180' : ''
                      }`}>
                        {/* Frente do card */}
                        <div className="absolute inset-0 w-full h-full backface-hidden bg-blue-600 text-white rounded-lg p-4 flex items-center justify-center text-center">
                          <p className="font-medium">{card.frente}</p>
                        </div>
                        {/* Verso do card */}
                        <div className="absolute inset-0 w-full h-full backface-hidden bg-green-600 text-white rounded-lg p-4 flex items-center justify-center text-center rotate-y-180">
                          <p className="font-medium">{card.verso}</p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        )}
      </main>
    </div>
  )
}

export default App

