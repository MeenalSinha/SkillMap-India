import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { recommendationsAPI, learningResourcesAPI } from '../services/api';
import {
  ArrowLeft, TrendingUp, Users, IndianRupee, Clock, Target,
  CheckCircle, ExternalLink, BookOpen, ChevronDown, ChevronUp,
  Info, Zap, Award
} from 'lucide-react';

function Recommendations({ user }) {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [expandedId, setExpandedId] = useState(null);
  const [resources, setResources] = useState({});

  useEffect(() => {
    loadRecommendations();
  }, [user]);

  const loadRecommendations = async () => {
    try {
      // Try to get existing recommendations
      let response = await recommendationsAPI.get(user.id);
      
      // If none exist, generate them
      if (response.data.length === 0) {
        response = await recommendationsAPI.generate(user.id, 3);
      }
      
      setRecommendations(response.data);
    } catch (error) {
      console.error('Failed to load recommendations:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadResources = async (skillId) => {
    if (resources[skillId]) return; // Already loaded
    
    try {
      const response = await learningResourcesAPI.getBySkill(skillId);
      setResources(prev => ({
        ...prev,
        [skillId]: response.data
      }));
    } catch (error) {
      console.error('Failed to load resources:', error);
    }
  };

  const toggleExpanded = (recId) => {
    if (expandedId === recId) {
      setExpandedId(null);
    } else {
      setExpandedId(recId);
      // Load resources for this skill
      const rec = recommendations.find(r => r.id === recId);
      if (rec) {
        loadResources(rec.skill_id);
      }
    }
  };

  const getDemandLevel = (score) => {
    if (score >= 70) return { text: 'High Demand', color: 'success' };
    if (score >= 40) return { text: 'Growing Demand', color: 'warning' };
    return { text: 'Moderate Demand', color: 'info' };
  };

  const getCompetitionLevel = (score) => {
    if (score <= 30) return { text: 'Low Competition', color: 'success' };
    if (score <= 60) return { text: 'Moderate Competition', color: 'warning' };
    return { text: 'High Competition', color: 'info' };
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="animate-pulse space-y-4">
            <div className="h-64 bg-gray-200 rounded-xl"></div>
            <div className="h-64 bg-gray-200 rounded-xl"></div>
            <div className="h-64 bg-gray-200 rounded-xl"></div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <Link to="/dashboard" className="inline-flex items-center text-gray-600 hover:text-gray-900 mb-4">
            <ArrowLeft className="w-5 h-5 mr-2" />
            Back to Dashboard
          </Link>
          <h1 className="text-3xl font-bold text-gray-900">
            Your Personalized Skill Recommendations
          </h1>
          <p className="text-gray-600 mt-2">
            AI-powered skill paths designed specifically for you
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {recommendations.length === 0 ? (
          <div className="card text-center py-12">
            <Target className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <h2 className="text-xl font-bold text-gray-900 mb-2">
              No recommendations yet
            </h2>
            <p className="text-gray-600 mb-6">
              Let's generate your personalized learning path!
            </p>
            <button
              onClick={loadRecommendations}
              className="btn-primary"
            >
              Generate Recommendations
            </button>
          </div>
        ) : (
          <div className="space-y-6">
            {recommendations.map((rec) => {
              const demand = getDemandLevel(rec.demand_score);
              const competition = getCompetitionLevel(rec.competition_score);
              const isExpanded = expandedId === rec.id;
              const skillResources = resources[rec.skill_id] || [];

              return (
                <div
                  key={rec.id}
                  className="card hover:shadow-lg transition-shadow"
                >
                  {/* Main Card Content */}
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex-1">
                      <div className="flex items-center gap-3 mb-3">
                        <span className="inline-flex items-center justify-center w-8 h-8 bg-primary-600 text-white rounded-full font-bold">
                          {rec.priority}
                        </span>
                        <h2 className="text-2xl font-bold text-gray-900">
                          {rec.skill_name}
                        </h2>
                        <span className={`badge badge-${demand.color}`}>
                          {demand.text}
                        </span>
                        {/* Employability Impact Badge (HIGH-IMPACT FEATURE) */}
                        <span className={`badge ${
                          rec.demand_score >= 70 && rec.competition_score <= 40 ? 'bg-green-100 text-green-800 border-2 border-green-300' :
                          rec.demand_score >= 50 ? 'bg-yellow-100 text-yellow-800 border-2 border-yellow-300' :
                          'bg-blue-100 text-blue-800 border-2 border-blue-300'
                        }`}>
                          ⚡ {
                            rec.demand_score >= 70 && rec.competition_score <= 40 ? 'High Employability Impact' :
                            rec.demand_score >= 50 ? 'Medium Employability Impact' :
                            'Growing Employability Impact'
                          }
                        </span>
                      </div>

                      {/* Key Metrics Grid */}
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="flex items-center gap-2 mb-1">
                            <TrendingUp className="w-4 h-4 text-green-600" />
                            <span className="text-xs text-gray-600">Demand Score</span>
                          </div>
                          <p className="text-xl font-bold text-gray-900">
                            {rec.demand_score.toFixed(0)}/100
                          </p>
                        </div>

                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="flex items-center gap-2 mb-1">
                            <Users className="w-4 h-4 text-blue-600" />
                            <span className="text-xs text-gray-600">Competition</span>
                          </div>
                          <p className="text-xl font-bold text-gray-900">
                            {rec.competition_score.toFixed(0)}/100
                          </p>
                          <p className={`text-xs badge-${competition.color} mt-1`}>
                            {competition.text}
                          </p>
                        </div>

                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="flex items-center gap-2 mb-1">
                            <Clock className="w-4 h-4 text-orange-600" />
                            <span className="text-xs text-gray-600">Time to Job</span>
                          </div>
                          <p className="text-xl font-bold text-gray-900">
                            {rec.time_to_employability_days}
                          </p>
                          <p className="text-xs text-gray-600">days</p>
                        </div>

                        <div className="bg-gray-50 rounded-lg p-3">
                          <div className="flex items-center gap-2 mb-1">
                            <IndianRupee className="w-4 h-4 text-green-600" />
                            <span className="text-xs text-gray-600">Income Range</span>
                          </div>
                          <p className="text-lg font-bold text-gray-900">
                            ₹{(rec.income_uplift_min / 1000).toFixed(0)}k-{(rec.income_uplift_max / 1000).toFixed(0)}k
                          </p>
                          <p className="text-xs text-gray-600">per month</p>
                        </div>
                      </div>

                      {/* Why This Skill - Explainability (HIGH-IMPACT FEATURE) */}
                      <div className="bg-gradient-to-r from-blue-50 to-indigo-50 border-2 border-blue-300 rounded-xl p-5 mb-4 shadow-sm">
                        <div className="flex items-start gap-3">
                          <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center flex-shrink-0">
                            <Info className="w-5 h-5 text-white" />
                          </div>
                          <div className="flex-1">
                            <h3 className="text-lg font-bold text-blue-900 mb-3 flex items-center gap-2">
                              🎯 Why This Skill Was Recommended
                              <span className="text-xs bg-blue-600 text-white px-2 py-0.5 rounded-full font-normal">
                                AI Explainability
                              </span>
                            </h3>
                            <div
                              className="text-sm text-blue-900 prose prose-sm leading-relaxed"
                              dangerouslySetInnerHTML={{
                                __html: rec.explanation.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                              }}
                            />
                            <div className="mt-3 pt-3 border-t border-blue-200">
                              <p className="text-xs text-blue-700 italic">
                                ✓ This recommendation is based on real-time labor market data and your personal profile
                              </p>
                            </div>
                          </div>
                        </div>
                      </div>

                      {/* Expected Job Roles */}
                      <div className="mb-4">
                        <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                          <Award className="w-4 h-4 text-primary-600" />
                          Expected Job Roles:
                        </h3>
                        <div className="flex flex-wrap gap-2">
                          {rec.expected_job_roles.map((role, idx) => (
                            <span
                              key={idx}
                              className="px-3 py-1 bg-primary-50 text-primary-700 rounded-full text-sm font-medium"
                            >
                              {role}
                            </span>
                          ))}
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Expand/Collapse Button */}
                  <button
                    onClick={() => toggleExpanded(rec.id)}
                    className="w-full flex items-center justify-center gap-2 py-3 text-primary-600 hover:text-primary-700 font-medium border-t border-gray-200"
                  >
                    {isExpanded ? (
                      <>
                        Hide Learning Path <ChevronUp className="w-5 h-5" />
                      </>
                    ) : (
                      <>
                        View Detailed Learning Path <ChevronDown className="w-5 h-5" />
                      </>
                    )}
                  </button>

                  {/* Expanded Content - Learning Path */}
                  {isExpanded && (
                    <div className="border-t border-gray-200 pt-6 mt-4">
                      {/* Learning Roadmap */}
                      <div className="mb-6">
                        <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                          <Zap className="w-5 h-5 text-primary-600" />
                          {rec.time_to_employability_days}-Day Learning Roadmap
                        </h3>
                        <div className="space-y-4">
                          {rec.learning_path.map((week, idx) => (
                            <div
                              key={idx}
                              className="border-l-4 border-primary-600 pl-4 py-2"
                            >
                              <div className="flex items-start justify-between mb-2">
                                <div>
                                  <span className="text-sm font-bold text-primary-600">
                                    Week {week.week}
                                  </span>
                                  <h4 className="text-lg font-bold text-gray-900">
                                    {week.title}
                                  </h4>
                                  <p className="text-sm text-gray-600">
                                    Duration: {week.duration_days} days
                                  </p>
                                </div>
                                <CheckCircle className="w-6 h-6 text-gray-300" />
                              </div>
                              <ul className="space-y-1 mb-2">
                                {week.objectives.map((obj, objIdx) => (
                                  <li
                                    key={objIdx}
                                    className="text-sm text-gray-700 flex items-start gap-2"
                                  >
                                    <span className="text-primary-600 mt-1">•</span>
                                    {obj}
                                  </li>
                                ))}
                              </ul>
                              <p className="text-xs text-gray-600 italic">
                                Resources: {week.resources}
                              </p>
                            </div>
                          ))}
                        </div>
                      </div>

                      {/* Learning Resources */}
                      <div>
                        <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                          <BookOpen className="w-5 h-5 text-primary-600" />
                          Free Learning Resources
                        </h3>
                        {skillResources.length > 0 ? (
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            {skillResources.map((resource) => (
                              <a
                                key={resource.id}
                                href={resource.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="border border-gray-200 rounded-lg p-4 hover:border-primary-300 hover:shadow-md transition-all group"
                              >
                                <div className="flex items-start justify-between mb-2">
                                  <h4 className="font-bold text-gray-900 group-hover:text-primary-600">
                                    {resource.title}
                                  </h4>
                                  <ExternalLink className="w-4 h-4 text-gray-400 group-hover:text-primary-600" />
                                </div>
                                <div className="flex items-center gap-4 text-sm text-gray-600">
                                  <span className="badge badge-info">{resource.platform}</span>
                                  <span>{resource.duration_hours}h</span>
                                  <span className="text-green-600 font-medium">{resource.cost}</span>
                                </div>
                              </a>
                            ))}
                          </div>
                        ) : (
                          <p className="text-gray-600 text-sm">
                            Loading resources...
                          </p>
                        )}
                      </div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </main>
    </div>
  );
}

export default Recommendations;
