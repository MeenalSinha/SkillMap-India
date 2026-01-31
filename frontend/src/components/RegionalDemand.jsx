import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { regionalDemandAPI } from '../services/api';
import {
  ArrowLeft, TrendingUp, TrendingDown, Minus, MapPin,
  Briefcase, IndianRupee, Target, BarChart3
} from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';

function RegionalDemand({ user }) {
  const [demandData, setDemandData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadRegionalDemand();
  }, [user]);

  const loadRegionalDemand = async () => {
    setLoading(true);
    setError('');
    
    try {
      const response = await regionalDemandAPI.get(user.state, user.district);
      setDemandData(response.data);
    } catch (err) {
      setError('Failed to load regional demand data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const getTrendIcon = (trend) => {
    switch (trend) {
      case 'Growing':
        return <TrendingUp className="w-4 h-4 text-green-600" />;
      case 'Declining':
        return <TrendingDown className="w-4 h-4 text-red-600" />;
      default:
        return <Minus className="w-4 h-4 text-gray-600" />;
    }
  };

  const getTrendColor = (trend) => {
    switch (trend) {
      case 'Growing':
        return 'success';
      case 'Declining':
        return 'warning';
      default:
        return 'info';
    }
  };

  const getDemandColor = (score) => {
    if (score >= 70) return '#22c55e'; // green
    if (score >= 40) return '#f59e0b'; // orange
    return '#3b82f6'; // blue
  };

  // Prepare chart data
  const chartData = demandData.slice(0, 8).map(item => ({
    name: item.skill_name.length > 15 ? item.skill_name.substring(0, 12) + '...' : item.skill_name,
    fullName: item.skill_name,
    demand: parseFloat(item.demand_score.toFixed(1)),
    openings: item.openings_count
  }));

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="animate-pulse space-y-4">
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
          <div className="flex items-start justify-between">
            <div>
              <div className="flex items-center gap-3 mb-2">
                <MapPin className="w-8 h-8 text-primary-600" />
                <h1 className="text-3xl font-bold text-gray-900">
                  Skills in Demand
                </h1>
                {/* Offline-First Indicator */}
                <span className="badge bg-green-50 text-green-700 border border-green-300" title="Works with limited connectivity">
                  📡 Offline-capable
                </span>
              </div>
              <p className="text-gray-600">
                Real-time skill demand analysis for <strong>{user.district}, {user.state}</strong>
              </p>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {error ? (
          <div className="card text-center py-12">
            <p className="text-red-600 mb-4">{error}</p>
            <button onClick={loadRegionalDemand} className="btn-primary">
              Retry
            </button>
          </div>
        ) : demandData.length === 0 ? (
          <div className="card text-center py-12">
            <Target className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <h2 className="text-xl font-bold text-gray-900 mb-2">
              No demand data available
            </h2>
            <p className="text-gray-600">
              We're collecting data for your region. Check back soon!
            </p>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Summary Stats */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="card">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Total Skills Tracked</p>
                    <p className="text-3xl font-bold text-gray-900">
                      {demandData.length}
                    </p>
                  </div>
                  <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center">
                    <Target className="w-6 h-6 text-primary-600" />
                  </div>
                </div>
              </div>

              <div className="card">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Total Job Openings</p>
                    <p className="text-3xl font-bold text-gray-900">
                      {demandData.reduce((sum, item) => sum + item.openings_count, 0)}
                    </p>
                  </div>
                  <div className="w-12 h-12 bg-success-100 rounded-lg flex items-center justify-center">
                    <Briefcase className="w-6 h-6 text-success-600" />
                  </div>
                </div>
              </div>

              <div className="card">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Avg. Salary Range</p>
                    <p className="text-2xl font-bold text-gray-900">
                      ₹{Math.round(demandData.reduce((sum, item) => sum + item.avg_salary_min, 0) / demandData.length / 1000)}k-
                      {Math.round(demandData.reduce((sum, item) => sum + item.avg_salary_max, 0) / demandData.length / 1000)}k
                    </p>
                  </div>
                  <div className="w-12 h-12 bg-warning-100 rounded-lg flex items-center justify-center">
                    <IndianRupee className="w-6 h-6 text-warning-600" />
                  </div>
                </div>
              </div>
            </div>

            {/* Demand Chart */}
            <div className="card">
              <h2 className="text-xl font-bold text-gray-900 mb-6 flex items-center gap-2">
                <BarChart3 className="w-6 h-6 text-primary-600" />
                Top Skills by Demand Score
              </h2>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
                  <YAxis label={{ value: 'Demand Score', angle: -90, position: 'insideLeft' }} />
                  <Tooltip
                    content={({ active, payload }) => {
                      if (active && payload && payload.length) {
                        return (
                          <div className="bg-white p-3 rounded-lg shadow-lg border border-gray-200">
                            <p className="font-bold text-gray-900">{payload[0].payload.fullName}</p>
                            <p className="text-sm text-gray-600">Demand: {payload[0].value}/100</p>
                            <p className="text-sm text-gray-600">Openings: {payload[0].payload.openings}</p>
                          </div>
                        );
                      }
                      return null;
                    }}
                  />
                  <Bar dataKey="demand" radius={[8, 8, 0, 0]}>
                    {chartData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={getDemandColor(entry.demand)} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>

            {/* Detailed List */}
            <div className="card">
              <h2 className="text-xl font-bold text-gray-900 mb-6">
                Detailed Skill Demand Analysis
              </h2>
              <div className="space-y-3">
                {demandData.map((item, index) => (
                  <div
                    key={index}
                    className="border border-gray-200 rounded-lg p-4 hover:border-primary-300 transition-colors"
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center gap-3 mb-2">
                          <h3 className="text-lg font-bold text-gray-900">
                            {item.skill_name}
                          </h3>
                          <span className={`badge badge-${getTrendColor(item.growth_trend)}`}>
                            {getTrendIcon(item.growth_trend)}
                            <span className="ml-1">{item.growth_trend}</span>
                          </span>
                        </div>
                        
                        <p className="text-sm text-gray-600 mb-3">
                          Related Job: <strong>{item.job_title}</strong>
                        </p>

                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                          <div>
                            <p className="text-xs text-gray-600 mb-1">Demand Score</p>
                            <div className="flex items-center gap-2">
                              <div className="flex-1 bg-gray-200 rounded-full h-2">
                                <div
                                  className="h-2 rounded-full"
                                  style={{
                                    width: `${item.demand_score}%`,
                                    backgroundColor: getDemandColor(item.demand_score)
                                  }}
                                />
                              </div>
                              <span className="text-sm font-bold text-gray-900">
                                {item.demand_score.toFixed(0)}
                              </span>
                            </div>
                          </div>

                          <div>
                            <p className="text-xs text-gray-600 mb-1">Job Openings</p>
                            <p className="text-lg font-bold text-gray-900">
                              {item.openings_count}
                            </p>
                          </div>

                          <div className="col-span-2">
                            <p className="text-xs text-gray-600 mb-1">Salary Range</p>
                            <p className="text-lg font-bold text-gray-900">
                              ₹{(item.avg_salary_min / 1000).toFixed(0)}k - ₹{(item.avg_salary_max / 1000).toFixed(0)}k
                              <span className="text-sm text-gray-600 font-normal ml-1">per month</span>
                            </p>
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Call to Action */}
            <div className="card bg-gradient-to-br from-primary-50 to-blue-100 border-primary-200">
              <div className="text-center py-6">
                <h3 className="text-xl font-bold text-gray-900 mb-2">
                  Ready to start learning?
                </h3>
                <p className="text-gray-700 mb-4">
                  Get personalized recommendations based on this demand data
                </p>
                <Link to="/recommendations" className="btn-primary">
                  View My Recommendations
                </Link>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default RegionalDemand;
